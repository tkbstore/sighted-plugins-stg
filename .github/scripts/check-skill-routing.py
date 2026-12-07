"""skill の選ばれ方を比べる質問のセット（evals/skill-routing.json）の形を検査する（#24 1-3）。

- JSON として読め、cases が 10〜22 件で、id が重ならないこと
- expected_skill・also_ok が、skills-src にある skill の名前（または expected_skill の null）であること
- allowed_tools が read_only_tools の中にあること。read_only_tools に、計測の実行・作成・変更・削除のツールを入れないこと
  （クレジットを使う・データを書き換えるツールを、評価で呼ばせないため）
- すべての skill が、expected_skill として 1 件以上あること

使い方: python check-skill-routing.py [--root リポジトリの根]
"""

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
MIN_CASES, MAX_CASES = 10, 22  # skill が 7 つになったので、1 つ 3 件ほどまで
WRITE_TOOL = re.compile(r"^(run|create|update|delete|preview)_")


def skill_names(root):
    names = set()
    for path in sorted((root / "skills-src").rglob("SKILL.md")):
        m = re.search(r"^name:\s*(\S+)\s*$", path.read_text(encoding="utf-8"), re.MULTILINE)
        if m:
            names.add(m.group(1))
    return names


def check(data, skills):
    errors = []
    read_only = set(data.get("read_only_tools", []))
    for tool in sorted(read_only):
        if WRITE_TOOL.match(tool):
            errors.append(f"read_only_tools に書き込み・実行のツールがあります: {tool}")
    cases = data.get("cases", [])
    if not MIN_CASES <= len(cases) <= MAX_CASES:
        errors.append(f"cases が {len(cases)} 件です（{MIN_CASES}〜{MAX_CASES} 件にする）")
    seen = set()
    for case in cases:
        cid = case.get("id", "(id なし)")
        if cid in seen:
            errors.append(f"{cid}: id が重なっています")
        seen.add(cid)
        if not case.get("query"):
            errors.append(f"{cid}: query がありません")
        expected = case.get("expected_skill")
        if expected is not None and expected not in skills:
            errors.append(f"{cid}: expected_skill「{expected}」という skill はありません")
        for name in case.get("also_ok", []):
            if name not in skills or name == expected:
                errors.append(f"{cid}: also_ok の「{name}」は、無い skill か expected_skill と同じです")
        for tool in case.get("allowed_tools", []):
            if tool not in read_only:
                errors.append(f"{cid}: allowed_tools の「{tool}」は read_only_tools にありません")
    missing = skills - {c.get("expected_skill") for c in cases}
    if missing:
        errors.append(f"expected_skill として 1 件も無い skill: {', '.join(sorted(missing))}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=pathlib.Path, default=ROOT)
    root = parser.parse_args().root.resolve()
    path = root / "evals/skill-routing.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"::error file={path}::読めません: {e}")
        return 1
    errors = check(data, skill_names(root))
    for message in errors:
        print(f"::error file=evals/skill-routing.json::{message}")
    if errors:
        return 1
    print(f"質問のセット: {len(data['cases'])} 件、問題なし")
    return 0


if __name__ == "__main__":
    sys.exit(main())
