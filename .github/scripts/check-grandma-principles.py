"""sighted-marketing-grandma の原則と、原則を選ぶ質問のセットの形を検査する（手元でも CI でも走る）。

- SKILL.md の索引が principles/ の各ファイルを 1 回ずつ指し、索引に無いファイルが無いこと
- 各原則のファイルに「当てはまる場面」「当てはまらない場面」「確認の問い」「やり方」「危ない案の型」があり、
  「やり方」と「危ない案の型」がそれぞれ 3〜5 個の箇条であること
- 索引の各行に「何をするか」が書いてあること
- evals/marketing-grandma-principles.json の expected・also_ok・must_not が、ある原則の名前で、互いに重ならないこと
- 索引で「場面限定」とした原則が、expected と must_not の両方に 1 件以上あること
  （その場面でだけ開くことを、開く側と開かない側の両方で見るため）

使い方: python check-grandma-principles.py [--root リポジトリの根]
"""

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
SKILL = "skills-src/sighted-marketing-grandma"
EVALS = "evals/marketing-grandma-principles.json"
FIELDS = ["当てはまる場面", "当てはまらない場面", "確認の問い", "やり方", "危ない案の型"]
LISTS = ["やり方", "危ない案の型"]


def sub_items(text, field):
    """「- field：」の下に続く字下げの箇条を数える。"""
    lines = text.splitlines()
    count, inside = 0, False
    for line in lines:
        if line.startswith(f"- {field}："):
            inside = True
            continue
        if inside:
            if line.startswith("  - "):
                count += 1
            else:
                break
    return count


def check(root):
    errors = []
    skill_dir = root / SKILL
    files = {p.stem for p in (skill_dir / "principles").glob("*.md")}
    index = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\|(.+)\|\s*`principles/([a-z0-9-]+)\.md`\s*\|\s*$", index, re.MULTILINE)
    named = [name for _, name in rows]
    for name in sorted(set(named)):
        if named.count(name) > 1:
            errors.append(f"索引が {name} を {named.count(name)} 回指しています")
    for name in sorted(set(named) - files):
        errors.append(f"索引の {name} に当たるファイルがありません")
    for name in sorted(files - set(named)):
        errors.append(f"principles/{name}.md が索引にありません")
    situational = {name for cells, name in rows if "場面限定" in cells}
    for cells, name in rows:
        parts = [c.strip() for c in cells.split("|")]
        if len(parts) < 3 or not parts[2]:
            errors.append(f"索引の {name} の行に「何をするか」がありません")
    for name in sorted(files):
        text = (skill_dir / "principles" / f"{name}.md").read_text(encoding="utf-8")
        for field in FIELDS:
            if f"- {field}：" not in text:
                errors.append(f"principles/{name}.md に「{field}」がありません")
        for field in LISTS:
            n = sub_items(text, field)
            if f"- {field}：" in text and not 3 <= n <= 5:
                errors.append(f"principles/{name}.md の「{field}」が {n} 個です（3〜5 個にする）")

    data = json.loads((root / EVALS).read_text(encoding="utf-8"))
    seen = set()
    expected_all, must_not_all = set(), set()
    for case in data.get("cases", []):
        cid = case.get("id", "(id なし)")
        if cid in seen:
            errors.append(f"{cid}: id が重なっています")
        seen.add(cid)
        if not case.get("query"):
            errors.append(f"{cid}: query がありません")
        groups = {k: set(case.get(k, [])) for k in ("expected", "also_ok", "must_not")}
        for key, names in groups.items():
            for name in sorted(names - files):
                errors.append(f"{cid}: {key} の「{name}」という原則はありません")
        for a, b in (("expected", "also_ok"), ("expected", "must_not"), ("also_ok", "must_not")):
            both = groups[a] & groups[b]
            if both:
                errors.append(f"{cid}: {a} と {b} に同じ原則があります: {', '.join(sorted(both))}")
        expected_all |= groups["expected"]
        must_not_all |= groups["must_not"]
    for name in sorted(situational - expected_all):
        errors.append(f"場面限定の {name} が、expected に 1 件もありません")
    for name in sorted(situational - must_not_all):
        errors.append(f"場面限定の {name} が、must_not に 1 件もありません")
    if not situational:
        errors.append("索引に「場面限定」の原則が 1 つもありません")
    return errors, len(seen), len(files), len(situational)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=pathlib.Path, default=ROOT)
    args = parser.parse_args()
    errors, cases, principles, situational = check(args.root.resolve())
    for e in errors:
        print(f"::error file={EVALS}::{e}")
    if errors:
        sys.exit(1)
    print(f"おばあちゃんの原則 {principles} 個（場面限定 {situational} 個）と質問 {cases} 件: 問題なし")


if __name__ == "__main__":
    main()
