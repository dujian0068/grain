"""从仓库源文件打包轻舟各角色可独立读取的 Skill。"""

import posixpath
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
OUTPUT = ROOT / "workspaces" / "knit"
ADVISOR = SKILLS / "grain-advisor"
LINK = re.compile(r"\[([^\]]+)\]\(([^()#\s]+\.md)(#[^)]*)?\)")


def pack(skill):
    files = {}
    pending = {
        path.relative_to(skill).as_posix(): path
        for path in skill.rglob("*")
        if path.suffix in {".md", ".yaml"} and not path.name.startswith(".")
    }

    def local_link(match):
        label, path, anchor = match.groups()
        if "://" in path:
            return match[0]
        target = (source.parent / path).resolve(strict=True)
        if target.is_relative_to(skill):
            return match[0]
        if (
            skill == ADVISOR
            and target.name == "SKILL.md"
            and target.parent.parent == SKILLS
        ):
            return f"{label} `{target.parent.name}`"
        # 保留综合投顾资料之间的相对路径，避免覆盖公司专项自己的 evidence.md。
        shared = target.relative_to(ADVISOR / "references")
        dest = f"references/advisor/{shared.as_posix()}"
        if dest not in files:
            pending[dest] = target
        relative = posixpath.relpath(dest, posixpath.dirname(name) or ".")
        return f"[{label}]({relative}{anchor or ''})"

    while pending:
        name, source = pending.popitem()
        content = source.read_text(encoding="utf-8")
        files[name] = LINK.sub(local_link, content) if name.endswith(".md") else content

    for name, content in files.items():
        for _, path, _ in LINK.findall(content):
            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), path))
            if "://" not in path and target not in files:
                raise ValueError(f"{skill.name}/{name} 未包含 {path}")

    with ZipFile(OUTPUT / f"{skill.name}.zip", "w") as archive:
        for name, content in sorted(files.items()):
            archive.writestr(ZipInfo(name), content, compress_type=ZIP_DEFLATED)
    print(f"{skill.name} · {len(files)} 个文件")


if __name__ == "__main__":
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for manifest in sorted(SKILLS.glob("grain-*/SKILL.md")):
        pack(manifest.parent)
