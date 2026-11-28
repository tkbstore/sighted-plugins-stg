"""skill の大きさと、description の使いどころの重なりを検査する（手元でも CI でも走る）。

大きさ
- SKILL.md の本文（frontmatter を除く）が 500 行未満であること
  （Anthropic 公式 skill-creator の目安「Keep SKILL.md under 500 lines」）
- description が 1024 文字以下であること（Agent Skills の仕様の上限）

重なり
- 同じプラグインの中で、2 つの skill の description が同じ使いどころの言葉を書いていないこと。
  モデルは description を読んで skill を選ぶので、同じ言葉を 2 つが書くと、どちらが選ばれるかが揺れる。
- 当たったら、どの skill の組で、どの言葉が重なったかを出す（言葉を出さない検査は誤りが見えない）。
- 比べる前に外すもの:
  - どの skill にも出てくる定型句（「〜ときに使う」「Use when」、製品名の Sighted、AEO の言い換え）
  - 別の skill へ振り向ける文（「〜は `sighted-setup` を使う」）。使いどころの主張ではないため
- 日本語は、端の助詞を落として 4 文字以上の共通部分、英語は機能語以外が 2 語以上続く共通部分を重なりとする。

既知の重なり（KNOWN）は、人が判断するまで CI を止めないための一覧。判断が済んだら消す。
KNOWN にあるのに、どのプラグインでも当たらなくなった項目もエラーにする（一覧が古くならないように）。
KNOWN はプラグインの名前を持たない（stg から prod へ移したあと、prod のクローンにもそのまま当てるため）。

使い方: python check-skill-descriptions.py [--root リポジトリの根]（既定はこのスクリプトのあるリポジトリ）
"""

import argparse
import itertools
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]

MAX_BODY_LINES = 500  # 未満であること
MAX_DESCRIPTION_CHARS = 1024
MIN_JA_CHARS = 4
MIN_EN_WORDS = 2

# どの skill にも出てくる定型句。重なりとして数えない（大文字小文字は区別しない）
BOILERPLATE = [
    r"ときに使う",
    r"で使う",
    r"に使う",
    r"を使う",
    r"手順",
    r"Sighted",
    r"AEO",
    r"AI\s*の回答での(露出|言及・引用)?",
    r"\bUse (when|before|for)\b",
    r"\bincluding\b",
]
EN_STOPWORDS = {
    "a",
    "an",
    "the",
    "and",
    "or",
    "to",
    "of",
    "in",
    "on",
    "for",
    "with",
    "any",
    "is",
    "are",
    "it",
    "its",
    "you",
    "your",
    "what",
    "how",
    "when",
    "before",
    "s",
}
EDGE_PARTICLES = "のをがにでとはもや"
SEP = "\x00"

UNDECIDED = "#24 1-2 で判断"
# (skill, skill, 言葉) → 扱い。判断が済んだら消す
KNOWN = {
    ("sighted-aeo-content-plan", "sighted-aeo-measure", "計測結果"): UNDECIDED,
    ("sighted-aeo-content-plan", "sighted-analysis", "計測結果"): UNDECIDED,
    ("sighted-aeo-measure", "sighted-analysis", "計測結果"): UNDECIDED,
    ("sighted-aeo-measure", "sighted-deliverable-check", "レポート"): UNDECIDED,
    ("sighted-analysis", "sighted-setup", "mcp tool"): UNDECIDED,
}

errors = []


def error(path, message):
    errors.append((path.relative_to(ROOT), message))


def set_root(root):
    global ROOT
    ROOT = root


def read_skill(path):
    text = path.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if not text.startswith("---") or len(parts) < 3:
        error(path, "frontmatter（--- で囲んだ部分）がありません")
        return None
    try:
        meta = yaml.safe_load(parts[1]) or {}
    except yaml.YAMLError as e:
        error(path, f"frontmatter が YAML として読めません: {e}")
        return None
    description = meta.get("description")
    if not isinstance(meta.get("name"), str) or not isinstance(description, str):
        error(path, "frontmatter に name と description（文字列）がありません")
        return None
    return meta["name"], description, parts[2]


def check_size(path, description, body):
    lines = body.strip("\n").count("\n") + 1
    if lines >= MAX_BODY_LINES:
        error(path, f"本文が {lines} 行あります（{MAX_BODY_LINES} 行未満にする）")
    if len(description) > MAX_DESCRIPTION_CHARS:
        error(path, f"description が {len(description)} 文字あります（{MAX_DESCRIPTION_CHARS} 文字以下にする）")


def drop_redirects(description, skill_names):
    """別の skill を `名前` で指す文を外す（振り向けであって、自分の使いどころではない）。"""
    sentences = re.split(r"(?<=[。.])\s*", description)
    pointers = [f"`{n}`" for n in skill_names]
    return " ".join(s for s in sentences if not any(p in s for p in pointers))


def normalize(description):
    text = description
    for pattern in BOILERPLATE:
        text = re.sub(pattern, SEP, text, flags=re.IGNORECASE)
    return text.lower()


def ja_segments(text):
    text = re.sub(r"[a-z0-9'\"_.,()\-/]+", SEP, text)
    text = re.sub(r"\s+", "", text)
    return [s for s in re.split(r"[\x00、。「」『』（）()・／/：:`]+", text) if s]


def en_words(text):
    return re.findall(r"[a-z0-9][a-z0-9'_-]*|\x00", text)


def maximal(found):
    return {x for x in found if not any(x != y and x in y for y in found)}


def common_ja(a, b):
    haystack = SEP.join(ja_segments(b))
    found = set()
    for seg in ja_segments(a):
        for i in range(len(seg)):
            for j in range(len(seg), i, -1):
                if seg[i:j] in haystack:
                    word = seg[i:j].strip(EDGE_PARTICLES)
                    if len(word) >= MIN_JA_CHARS:
                        found.add(word)
                    break
    return maximal(found)


def common_en(a, b):
    words, haystack = en_words(a), " ".join(en_words(b))
    found = set()
    for i in range(len(words)):
        for j in range(len(words), i + MIN_EN_WORDS - 1, -1):
            seq = words[i:j]
            if SEP in seq or sum(w not in EN_STOPWORDS for w in seq) < MIN_EN_WORDS:
                continue
            if " ".join(seq) in haystack:
                found.add(" ".join(seq))
                break
    return maximal(found)


def check_plugin(plugin_dir):
    skills = {}
    for path in sorted(plugin_dir.glob("skills/*/SKILL.md")):
        read = read_skill(path)
        if read is None:
            continue
        name, description, body = read
        check_size(path, description, body)
        skills[name] = (path, description)

    names = list(skills)
    texts = {n: normalize(drop_redirects(d, [m for m in names if m != n])) for n, (_, d) in skills.items()}
    hits = set()
    for a, b in itertools.combinations(sorted(names), 2):
        for word in sorted(common_ja(texts[a], texts[b]) | common_en(texts[a], texts[b])):
            key = (a, b, word)
            hits.add(key)
            if key in KNOWN:
                print(f"既知の重なり（{KNOWN[key]}）: {plugin_dir.name} の {a} と {b}: 「{word}」")
            else:
                error(skills[a][0], f"description の使いどころが {b} と重なっています: 「{word}」")
    return hits


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=pathlib.Path, default=ROOT, help="検査するリポジトリの根")
    set_root(parser.parse_args().root.resolve())
    plugins = ROOT / "plugins"
    plugin_dirs = sorted(p for p in plugins.iterdir() if (p / "skills").is_dir()) if plugins.is_dir() else []
    if not plugin_dirs:
        print(f"::error::{plugins} に skills/ を持つプラグインがありません")
        sys.exit(1)
    hits = set()
    for plugin_dir in plugin_dirs:
        hits |= check_plugin(plugin_dir)
    for a, b, word in sorted(set(KNOWN) - hits):
        error(plugins, f"KNOWN の「{word}」（{a} と {b}）はもう当たりません。KNOWN から消してください")
    if errors:
        for path, message in errors:
            print(f"::error file={path}::{message}")
        sys.exit(1)
    print("skill の大きさと description の重なり: 問題なし")


if __name__ == "__main__":
    main()
