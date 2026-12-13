"""Install only this skill's published files. Never merge an existing directory."""

import argparse
import shutil
import sys
from pathlib import Path


SKILL = "caac-powerbank-feedback"
ROOT = Path(__file__).resolve().parent
DESTINATIONS = {
    "antigravity": ".gemini/config/skills",
    "claude": ".claude/skills",
    "codex": ".agents/skills",
    "omp": ".omp/agent/skills",
    "cursor": ".cursor/skills",
}
FILES = (
    "SKILL.md",
    "assets/template.docx",
    "references/draft-summary.md",
    "references/arguments.md",
    "references/delivery.md",
    "scripts/generate_feedback_docx.py",
)


def install(client):
    destination = Path.home() / DESTINATIONS[client] / SKILL
    try:
        destination.mkdir(parents=True)
    except FileExistsError:
        print(f"{client}: 已存在，未覆盖：{destination}", file=sys.stderr)
        return False
    try:
        for relative in FILES:
            target = destination / relative
            target.parent.mkdir(exist_ok=True)
            shutil.copyfile(ROOT / "skills" / SKILL / relative, target)
        shutil.copyfile(ROOT / "LICENSE", destination / "LICENSE")
    except OSError:
        shutil.rmtree(destination)
        raise
    print(f"{client}: 已安装到 {destination}")
    return True


def main():
    parser = argparse.ArgumentParser(description="将技能复制到指定客户端的默认用户目录，不修改配置。")
    parser.add_argument("client", choices=[*DESTINATIONS, "all"])
    client = parser.parse_args().client
    success = True
    for key in DESTINATIONS if client == "all" else [client]:
        try:
            if not install(key):
                success = False
        except OSError as error:
            print(f"{key}: 安装失败：{error}", file=sys.stderr)
            success = False
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
