"""stg で検証した skill を、手元の prod のクローンへ移す（#25）。

やること
1. stg の `sources`（git で管理しているファイル）に、`.github/sync-to-prod.toml` の置き換えを上から順に当てる
2. 置き換えたあとに `leftover` の語が残っていたら、ファイルと行を出して止める（prod には何も書かない）。
   prod の `sources` にあって stg に無いファイルがあっても止める
3. 差が無ければ「移すものなし」で終える。`--check-only` なら、差のあるファイルを出して終える
4. 書いたあと、prod の `check-skill-copies.sh` の対応表どおりにプラグインへコピーし、版を上げ、
   prod の検査（`check-skill-copies.sh`・`check-manifests.py`）と、stg の
   `check-skill-descriptions.py --root <prod>` を走らせる

やらないこと: prod での commit・push・PR、置き換えのリストを書き換えること。

使い方: python sync-to-prod.py --prod <prod のクローン> [--bump patch|minor] [--check-only]
"""

import argparse
import json
import pathlib
import re
import subprocess
import sys
import tomllib

STG = pathlib.Path(__file__).resolve().parents[2]
CONFIG = STG / ".github/sync-to-prod.toml"
VERSION = re.compile(r'("version"\s*:\s*")(\d+)\.(\d+)\.(\d+)(")')


class Stop(Exception):
    """移すのをやめる理由。prod に書く前に投げる。"""


def git(repo, *args):
    done = subprocess.run(["git", "-C", str(repo), *args], check=False, capture_output=True, text=True)
    if done.returncode != 0:
        raise Stop(f"git {' '.join(args)}（{repo}）が失敗しました: {done.stderr.strip()}")
    return done.stdout


def tracked(repo, sources):
    return sorted(p for p in git(repo, "ls-files", "-z", "--", *sources).split("\0") if p)


def load_config():
    config = tomllib.loads(CONFIG.read_text(encoding="utf-8"))
    for key in ("sources", "leftover", "version_files", "replace"):
        if key not in config:
            raise Stop(f"{CONFIG.relative_to(STG)} に {key} がありません")
    return config


def apply(text, replaces):
    for r in replaces:
        text = text.replace(r["from"], r["to"])
    return text


def transform(config):
    """stg の対象ファイル → {prod での相対パス: 中身}。残った語があれば止める。"""
    leftover = re.compile(config["leftover"], re.IGNORECASE)
    out, found = {}, []
    for rel in tracked(STG, config["sources"]):
        dst = apply(rel, config["replace"])
        body = apply((STG / rel).read_text(encoding="utf-8"), config["replace"])
        if leftover.search(dst):
            found.append(f"{rel}: パスに残っています → {dst}")
        for n, line in enumerate(body.splitlines(), 1):
            if leftover.search(line):
                found.append(f"{rel}:{n}: {line.strip()}")
        out[dst] = body
    if found:
        raise Stop("置き換えのリストに無い差が残っています（リストに足すかは人が判断する）:\n  " + "\n  ".join(found))
    return out


def plan(prod, config, files):
    extra = sorted(set(tracked(prod, config["sources"])) - set(files))
    if extra:
        raise Stop("prod にだけあるファイルがあります（消すかは人が判断する）:\n  " + "\n  ".join(extra))
    changed = []
    for rel, body in files.items():
        target = prod / rel
        if not target.is_file() or target.read_text(encoding="utf-8") != body:
            changed.append(rel)
    return changed


def copy_pairs(prod):
    """prod の check-skill-copies.sh の対応表（原稿 コピー）を読む。"""
    script = (prod / ".github/scripts/check-skill-copies.sh").read_text(encoding="utf-8")
    block = re.search(r"^pairs='\n(.*?)^'", script, re.DOTALL | re.MULTILINE)
    if not block:
        raise Stop("prod の check-skill-copies.sh に pairs の対応表が見つかりません")
    return [line.split() for line in block.group(1).splitlines() if line.strip()]


def bump(prod, config, part):
    versions = {}
    for rel in config["version_files"]:
        m = VERSION.search((prod / rel).read_text(encoding="utf-8"))
        if not m:
            raise Stop(f"prod の {rel} に version がありません")
        versions[rel] = tuple(int(x) for x in m.group(2, 3, 4))
    if len(set(versions.values())) != 1:
        raise Stop(f"prod の版が Claude 用と Codex 用で違います: {versions}")
    major, minor, patch = next(iter(versions.values()))
    new = (major, minor + 1, 0) if part == "minor" else (major, minor, patch + 1)
    return versions, ".".join(map(str, new))


def write_version(prod, rel, new):
    path = prod / rel
    text = VERSION.sub(lambda m: f"{m.group(1)}{new}{m.group(5)}", path.read_text(encoding="utf-8"), count=1)
    json.loads(text)  # 壊していないこと
    path.write_text(text, encoding="utf-8")


def run_checks(prod):
    checks = [
        ["bash", ".github/scripts/check-skill-copies.sh"],
        [
            "uv",
            "run",
            "--no-project",
            "-q",
            "--with",
            "jsonschema==4.25.1",
            "--with",
            "pyyaml==6.0.2",
            "python",
            ".github/scripts/check-manifests.py",
        ],
        [
            "uv",
            "run",
            "--no-project",
            "-q",
            "--with",
            "pyyaml==6.0.2",
            "python",
            str(STG / ".github/scripts/check-skill-descriptions.py"),
            "--root",
            str(prod),
        ],
    ]
    failed = []
    for cmd in checks:
        done = subprocess.run(cmd, check=False, cwd=prod, capture_output=True, text=True)
        status = "OK" if done.returncode == 0 else f"失敗（{done.returncode}）"
        print(f"検査 {' '.join(cmd[-3:]) if 'uv' in cmd else ' '.join(cmd)}: {status}")
        if done.returncode != 0:
            print(done.stdout + done.stderr)
            failed.append(cmd)
    return failed


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--prod", type=pathlib.Path, required=True, help="prod（tkbstore/sighted-plugin）の手元のクローン"
    )
    parser.add_argument("--bump", choices=("patch", "minor"), default="patch")
    parser.add_argument("--check-only", action="store_true", help="prod に書かず、移す差だけを出す")
    args = parser.parse_args()
    prod = args.prod.resolve()

    config = load_config()
    if git(STG, "status", "--porcelain", "--", *config["sources"]).strip():
        raise Stop("stg の対象に commit していない変更があります（どの commit から移したかが言えなくなる）")
    if not args.check_only and git(prod, "status", "--porcelain").strip():
        raise Stop(f"prod のクローンに commit していない変更があります: {prod}")

    files = transform(config)
    changed = plan(prod, config, files)
    stg_commit = git(STG, "rev-parse", "--short", "HEAD").strip()
    if not changed:
        print(f"移すものなし: stg {stg_commit} の {', '.join(config['sources'])} は、置き換えると prod と同じ")
        return 0
    print("prod で変わるファイル:\n  " + "\n  ".join(changed))
    if args.check_only:
        return 0

    for rel in changed:
        (prod / rel).parent.mkdir(parents=True, exist_ok=True)
        (prod / rel).write_text(files[rel], encoding="utf-8")
    for src, dst in copy_pairs(prod):
        (prod / dst).write_bytes((prod / src).read_bytes())
    old, new = bump(prod, config, args.bump)
    for rel in config["version_files"]:
        write_version(prod, rel, new)
    print(f"版: {'.'.join(map(str, next(iter(old.values()))))} → {new}")

    if run_checks(prod):
        print(f"検査が通りません。prod のクローン（{prod}）を確かめてください（戻すなら git checkout .）")
        return 1
    print(f"書き終えました。prod の commit メッセージに「stg {stg_commit} から移す」と書けます。push・PR は人が行う")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Stop as e:
        print(f"止めました: {e}", file=sys.stderr)
        sys.exit(2)
