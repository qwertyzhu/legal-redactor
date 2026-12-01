"""Archive the public TRACE report only when it matches the requested SkillHub version."""

import argparse
import json
from pathlib import Path
from urllib.request import urlopen


API = "https://api.skillhub.cn/api/v1/skills/legal-document-redactor"
NAMESPACE = "indiv-lawyerzhu"
ARCHIVE = Path(__file__).resolve().parents[1] / "docs" / "trace"


def read_public(endpoint: str) -> dict:
    with urlopen(f"{API}/{endpoint}?namespace={NAMESPACE}", timeout=30) as response:
        return json.load(response)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", help="SkillHub version, for example 1.0.10")
    version = parser.parse_args().version
    versions = read_public("versions")["versions"]
    match = next((item for item in versions if item["version"] == version), None)
    if match is None:
        parser.exit(1, f"SkillHub 还未公开版本 {version}。\n")
    report = read_public("evaluation")
    if report["versionId"] != match["versionId"]:
        parser.exit(1, f"当前公开评测对应其他版本，{version} 的记录尚未取得。\n")
    ARCHIVE.mkdir(parents=True, exist_ok=True)
    target = ARCHIVE / f"{version}.json"
    if target.exists():
        if json.loads(target.read_text(encoding="utf-8")) != report:
            parser.exit(1, f"{target.name} 已留档，平台结果已变更。请另存此次评测。\n")
    else:
        target.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
