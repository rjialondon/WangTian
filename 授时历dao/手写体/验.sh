#!/bin/sh
# 主文件：授時歷.dao（由 合.py 拼 片 而成；改片後重跑合）
# 验：合 → 香炉（草一）跑 → 与 对拍靶.tsv（rust --对拍 之出）逐行比
# 用法：sh 验.sh                      合全部片，比全部
#       PIAN=五星 sh 验.sh 平合 諸段    只合 基＋五星 片，只比以所给标签起首之行
set -eu
# 望天按普通卷验，不继承调用者的鼎权档。
unset DINGQUAN
D=$(cd "$(dirname "$0")" && pwd)
# 寻香炉之序：① XL 所指 ② PATH 中名「香炉」者 ③ 仓内 香炉成品/解/ 下本机平台之成品。见 香炉成品/说明.md。
if [ -n "${XL:-}" ]; then
  H="$XL"
  [ -x "$H" ] || { echo "〔未见香炉〕XL 所指不在或不可执行：$XL"; exit 2; }
else
  H=$(command -v 香炉 2>/dev/null || true)
  if [ -z "$H" ]; then          # ③ 仓内已解之成品（先跑仓根 sh 香炉成品/取.sh）
    R="$D"; while [ "$R" != / ] && [ ! -d "$R/香炉成品" ]; do R=$(dirname "$R"); done
    case "$(uname -s)-$(uname -m)" in Darwin-arm64) P=macos-arm64;; Linux-aarch64|Linux-arm64) P=linux-arm64;; Linux-x86_64|Linux-amd64) P=linux-x86_64;; *) P=无;; esac
    [ -x "$R/香炉成品/解/香炉-$P/香炉" ] && H="$R/香炉成品/解/香炉-$P/香炉"
  fi
  [ -n "$H" ] || { echo "〔未见香炉〕无器则道码不可跑（码可读）。取法三：XL=/路径/香炉 sh 验.sh；或置香炉于 PATH；或于仓根 sh 香炉成品/取.sh 解开随仓之成品（所有平台见 香炉成品/说明.md）。"; exit 2; }
fi
# 验场保留合件、输出与讯；失败时亦可据此复查。
T=$(mktemp -d "${TMPDIR:-/tmp}/授时历手写体.XXXXXX")
echo "（验场：${T}）"
# 片名以 ASCII 变量 PIAN 传（中文变量名 sh 不认、zsh 亦不传）
if [ -n "${PIAN:-}" ]; then
  python3 -B "$D/合.py" --出 "$T/授時歷.dao" --片 "$PIAN"
else
  python3 -B "$D/合.py" --出 "$T/授時歷.dao"
  if ! cmp -s "$T/授時歷.dao" "$D/授時歷.dao"; then
    echo "❗ 授時歷.dao 与 片 不同步：改片後须重跑 python3 合.py" >&2
    exit 1
  fi
fi
S="$D/../对拍靶.tsv"
L="$D/../恰算登账.tsv"
if ( cd "$T" && "$H" "$T/授時歷.dao" > "$T/草一.tsv" 2>"$T/讯" ); then
  :
else
  run_status=$?
  echo "〔香炉失败〕退出码 ${run_status}（见 $T/讯）" >&2
  tail -n 40 "$T/讯" >&2
  exit "$run_status"
fi
# 现役判词以句首字归头；失败依退出码，不以正常文句中的「错」字猜断。
n=$(grep -c "立而未召" "$T/讯" || :)
[ "$n" = 0 ] || echo "〔香炉提醒〕$n 益立而未召（元史所载之率留而不召·见 $T/讯）"
# 标签按字面前缀筛选；账必须逐条对应，比较失败直接返回非零。
python3 - "$S" "$T/草一.tsv" "$L" "$T" "$@" <<'PYX'
import sys
from collections import Counter
from pathlib import Path

标签 = tuple(sys.argv[5:])
def 入选(行):
    return not 标签 or 行.startswith(标签)
def 读行(路径):
    with open(路径, encoding="utf-8", newline="") as 文件:
        return 文件.read().split("\n")
甲 = [行 for 行 in 读行(sys.argv[1]) if 入选(行)]
乙 = [行 for 行 in 读行(sys.argv[2]) if 入选(行)]
for 名, 行列 in (("甲", 甲), ("乙", 乙)):
    Path(sys.argv[4], 名).write_text("\n".join(行列), encoding="utf-8")
if not any(甲):
    print("❗ 本次标签未命中任何靶行" if 标签 else "❗ 对拍靶为空")
    sys.exit(1)
账 = []
靶 = None
for 号, 行 in enumerate(读行(sys.argv[3]), 1):
    if not 行 or 行.startswith("#"):
        continue
    if 行.startswith("靶\t") and 靶 is None:
        靶 = 行[2:]
    elif 行.startswith("恰\t") and 靶 is not None:
        if 靶 == 行[2:]:
            sys.exit(f"❗ 恰算登账第 {号} 行并无差异")
        if 入选(靶):
            账.append((靶, 行[2:]))
        靶 = None
    else:
        sys.exit(f"❗ 恰算登账第 {号} 行未按「靶、恰」成对")
if 靶 is not None:
    sys.exit("❗ 恰算登账末条缺「恰」行")
if len(甲) != len(乙):
    print(f"❗ 行数不同：靶 {len(甲)} · 道码 {len(乙)}")
    sys.exit(1)
# 逐行、逐条计数，不用集合吞掉重复差异；旧账消失也须失败。
差 = Counter((a, b) for a, b in zip(甲, 乙) if a != b)
账 = Counter(账)
多, 少 = 差 - 账, 账 - 差
if not 多 and not 少:
    print(f"✅ 草一 {sum(1 for a, b in zip(甲, 乙) if a == b and a)} 行与靶逐字同；{sum(差.values())} 行恰算与双精度之差，皆已登账")
else:
    print("❗ 与靶之差与登账不合：")
    for (a, b), 数 in sorted(多.items())[:20]:
        print(f"  账外之差（{数} 条）：靶 {a}\n            道码 {b}")
    for (a, b), 数 in sorted(少.items())[:20]:
        print(f"  账有而今无（{数} 条）：靶 {a}")
    sys.exit(1)
PYX
echo "（合件：$T/授時歷.dao）"
