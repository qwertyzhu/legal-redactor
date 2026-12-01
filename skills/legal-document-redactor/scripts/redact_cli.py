#!/usr/bin/env python3
"""Run the CLI from a release bundle, source checkout or installed wheel."""

from __future__ import annotations

import sys
from pathlib import Path

def _bootstrap() -> int:
    skill = Path(__file__).resolve().parent.parent
    src = skill / "src"
    if not src.is_dir() and skill.parent.name == "skills":
        src = skill.parent.parent / "src"
    if (src / "legal_redactor").is_dir():
        sys.path.insert(0, str(src))
    try:
        from legal_redactor.cli import main
    except ImportError as exc:
        print(
            f"CLI 加载失败：{exc}\n"
            "请在解压包或仓库中含 pyproject.toml 的目录运行 python -m pip install .\n"
            "只复制了技能目录时，按 SKILL.md 安装同版 wheel。",
            file=sys.stderr,
        )
        return 3
    return int(main() or 0)


if __name__ == "__main__":
    raise SystemExit(_bootstrap())
