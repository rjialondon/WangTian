#!/bin/sh
# 主文件：授時歷.dao（由 合.py 拼 片 而成；改片後重跑合）
# 验：合 → 香炉（草一）跑 → 与 对拍靶.tsv（rust --对拍 之出）逐行比
# 用法：sh 验.sh                      合全部片，比全部
#       PIAN=五星 sh 验.sh 平合 諸段    只合 基＋五星 片，只比以所给标签起首之行
D=$(cd "$(dirname "$0")" && pwd)
H="${XL:-$D/../../../../道码/不周宫2.0/古蜀草舍/香炉}"
[ -x "$H" ] || { echo "〔未见香炉〕道码之编译器香炉暂未公开：码可读，暂不可跑。已有香炉者以 XL=/路径/香炉 sh 验.sh 指定。"; exit 2; }
T=$(mktemp -d "${TMPDIR:-/tmp}/授时历手写体.XXXXXX")
# 片名以 ASCII 变量 PIAN 传（中文变量名 sh 不认、zsh 亦不传）
if [ -n "$PIAN" ]; then python3 "$D/合.py" --出 "$T/授時歷.dao" --片 "$PIAN"; else python3 "$D/合.py" --出 "$T/授時歷.dao"; fi
[ -n "$PIAN" ] || cmp -s "$T/授時歷.dao" "$D/授時歷.dao" || echo "❗ 授時歷.dao 与 片 不同步：改片後须重跑 python3 合.py"
( cd "$T" && "$H" "$T/授時歷.dao" > "$T/草一.tsv" 2>"$T/讯" ) || true
if [ $# -gt 0 ]; then
  P=$(printf '%s\n' "$@" | sed 's/^/^/' | paste -sd'|' -)
  grep -E "$P" "$D/../对拍靶.tsv" > "$T/甲" || true; grep -E "$P" "$T/草一.tsv" > "$T/乙" || true
else
  cp "$D/../对拍靶.tsv" "$T/甲"; cp "$T/草一.tsv" "$T/乙"
fi
grep -q "错" "$T/讯" "$T/草一.tsv" && { echo "〔香炉报错〕"; grep -h -A3 "错" "$T/讯" "$T/草一.tsv" | head -8; }
n=$(grep -c "立而未召" "$T/讯"); [ "$n" = 0 ] || echo "〔香炉提醒〕$n 益立而未召（元史所载之率留而不召·见 $T/讯）"
python3 - "$T/甲" "$T/乙" "$D/../恰算登账.tsv" <<'PYX'
import sys
甲 = open(sys.argv[1], encoding="utf-8").read().split("\n"); 乙 = open(sys.argv[2], encoding="utf-8").read().split("\n")
账 = []; 靶 = None
for l in open(sys.argv[3], encoding="utf-8"):
    l = l.rstrip("\n")
    if l.startswith("靶\t"): 靶 = l[2:]
    elif l.startswith("恰\t"): 账.append((靶, l[2:]))
账 = {p for p in 账 if p[0] in 甲}                      # 只比本次所验之行
if len(甲) != len(乙): print(f"❗ 行数不同：靶 {len(甲)} · 道码 {len(乙)}"); sys.exit(1)
差 = {(a, b) for a, b in zip(甲, 乙) if a != b}
多, 少 = 差 - 账, 账 - 差
if not 多 and not 少:
    print(f"✅ 草一 {sum(1 for a, b in zip(甲, 乙) if a == b and a)} 行与靶逐字同；{len(差)} 行恰算与双精度之差，皆已登账")
else:
    print("❗ 与靶之差与登账不合：")
    for a, b in sorted(多)[:20]: print(f"  账外之差：靶 {a}\n            道码 {b}")
    for a, b in sorted(少)[:20]: print(f"  账有而今无：靶 {a}")
    sys.exit(1)
PYX
echo "（合件：$T/授時歷.dao）"
