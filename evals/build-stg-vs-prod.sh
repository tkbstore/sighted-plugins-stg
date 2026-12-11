#!/usr/bin/env bash
# 本番プラグインの写しに stg の skill を入れた「版 B」を、一時フォルダに作る。
# 本番のリポジトリには書かず、push もしない。evals/stg-vs-prod.json と一緒に、
# sighted-scenarios の tools/sighted-e2e/plugin_diff.py で本番プラグイン（版 A）と比べる。
#
# 使い方: evals/build-stg-vs-prod.sh <sighted-plugin のクローン>
# 最後の行に版 B のフォルダ（--plugin-dir に渡す）を出す。
set -euo pipefail

stg=$(cd "$(dirname "$0")/.." && pwd)
prod_src=${1:?本番プラグインのリポジトリ（tkbstore/sighted-plugin）のクローンのパスを渡してください}

work=$(mktemp -d)
git clone -q "$prod_src" "$work/sighted-plugin"
prod="$work/sighted-plugin"

python3 "$stg/.github/scripts/sync-to-prod.py" --prod "$prod" >&2

# sync-to-prod.py は本番の写しの対応表にある skill しか plugins/ に配らない。
# 本番にまだ無い skill は、置き換え済みの skills-src から手で入れる。
for dir in "$prod"/skills-src/sighted-*/; do
  name=$(basename "$dir")
  if [ ! -d "$prod/plugins/sighted/skills/$name" ]; then
    cp -R "$dir" "$prod/plugins/sighted/skills/$name"
    echo "版 B に足した skill: $name" >&2
  fi
done

if grep -rniE "stg|ステージング|staging" "$prod/plugins/sighted" >&2; then
  echo "版 B に stg の言葉が残っています。上の行を確かめてください" >&2
  exit 1
fi
grep -q '"https://mcp.sighted-aeo.com/mcp"' "$prod/plugins/sighted/.mcp.json" \
  || { echo "版 B のつなぎ先が本番になっていません" >&2; exit 1; }

if command -v claude >/dev/null; then
  claude plugin validate --strict "$prod/plugins/sighted" >&2
fi

echo "$prod/plugins/sighted"
