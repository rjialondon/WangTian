#!/bin/sh
# 望天 · 总复跑 —— **一条命令，把这一支从头验到尾**
#
# 〔此件与各版之 复跑.sh 之别·二者不可相代〕
#   各版之 复跑.sh 答的是：「**只拿走这一版的人**，能不能离线自验这一版？」
#     —— 四张说明纸皆书「本册可独立读」「独立交付」，故其验必须住在各版目录之内。
#   本件答的是：「**四版同印否？五十四条闸全绿否？**」
#     —— 跨版之事，任何一版装不下。
#   **只有总复跑，则外人取走 C 版一个目录什么也验不了；**
#   **只有版内复跑，则「四版同印」这个最硬的凭据无人跑。**
#
# 〔0922 立此件之由〕此前四版各有一份 0919 之跑机回执，係 0919 手跑之快照，
#   其後三日码屡改而它不动（六处「週天度」犹在），**而无一物生它、无一物查它** ——
#   与 `本紀朔·天文外证` 之死字典同病：**看着像凭据，其实是照片。**
#   **回执可重生 ≠ 回执是活的** —— 故三层缺一不可：
#     ① 各版之复跑（生）· ② 本件（合）· ③ 内查之条（守其新旧）
#
# 〔变量名皆用西文〕`sh` 之变量名不得用中文（POSIX 只许 [A-Za-z_]）—— 语法所迫。
# 〔所需〕rustc · c++ · cc · python3。缺其一者，该版之节自报而跳过，余节仍跑。
# 〔退出码〕0 ＝ 尽合；1 ＝ 有异。
set -e
cd "$(dirname "$0")"
BAD=0
T="${TMPDIR:-/tmp}"

md5of() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }

echo "════════════════════════════════════════════════════════════════"
echo "  望天 · 总复跑　—— 授時歷四版"
echo "════════════════════════════════════════════════════════════════"

echo ""
echo "── 一 · 各版自验（各跑其目录内之 复跑.sh）──"
for V in rust cpp c py; do
    D="授时历$V"
    if [ ! -f "$D/复跑.sh" ]; then echo "  ❗ $V：无 $D/复跑.sh"; BAD=1; continue; fi
    if sh "$D/复跑.sh" > "$T/复跑.$V.txt" 2>&1; then
        echo "  ✅ $V 版自验尽合"
    else
        echo "  ❗ $V 版自验**有异** —— 详见 $T/复跑.$V.txt"
        sed -n 's/^/       /p' "$T/复跑.$V.txt" | grep '❗' || true
        BAD=1
    fi
done

echo ""
echo "── 二 · 四版同印否（此係本件之所以不可省）──"
# 〔0922 自劾·此节曾量了四遍 rust〕初版之 cpp／c 复跑**编的是 rust 之编行**，编不过而管道吞其败，
#   遂跑前一轮 rust 留下之二进制 —— 此节所比之「四版之印」，**其中三份是 rust**。
#   今各版复跑编之败即止、临时件以版名分之、回执须自报其版；此节亦加比補拍。
for V in rust cpp c; do
    P=$(grep '^主对拍' "授时历$V/对拍印.txt" 2>/dev/null | awk '{print $2}')
    Q=$(grep '^補拍'   "授时历$V/对拍印.txt" 2>/dev/null | awk '{print $2}')
    printf '  %-5s 主 %s  補 %s\n' "$V" "${P:-—}" "${Q:-—}"
done
P=$(grep '^主对拍' 授时历py/对拍印.txt 2>/dev/null | awk '{print $2}')
Q=$(python3 補拍·取py.py | md5 -q 2>/dev/null || python3 補拍·取py.py | md5sum | cut -d' ' -f1)
printf '  %-5s 主 %s  補 %s\n' py "${P:-—}" "${Q:-—}"
N=$(cat 授时历*/对拍印.txt 2>/dev/null | grep '^主对拍' | awk '{print $2}' | sort -u | wc -l | tr -d ' ')
M=$( { cat 授时历rust/对拍印.txt 授时历cpp/对拍印.txt 授时历c/对拍印.txt | grep '^補拍' | awk '{print $2}'; echo "$Q"; } | sort -u | wc -l | tr -d ' ')
if [ "$N" = 1 ]; then echo "  ✅ **四版主对拍同印**"; else echo "  ❗ **四版主对拍不同印**（异 $N 种）"; BAD=1; fi
if [ "$M" = 1 ]; then echo "  ✅ **四版補拍同印**"; else echo "  ❗ **四版補拍不同印**（异 $M 种）"; BAD=1; fi

echo ""
echo "── 二之一 · 三版研究之数同否（研究四篇，rust／cpp／c 三版皆有）──"
echo "   〔只比其数之序列 —— 三版之排版折行本不同，比全文则必异，而异不在算〕"
if python3 - <<'PYX'
import re, sys
def 数(p): return [float(m.group(0)) for m in re.finditer(r"[-+]?\d+(?:\.\d+)?(?:e[-+]?\d+)?", open(p, encoding="utf-8").read())]
R = {v: 数(f"授时历{v}/研究回执.txt") for v in ("rust", "cpp", "c")}
ok = R["rust"] == R["cpp"] == R["c"]
print(f"  {'✅' if ok else '❗'} 三版研究之数 {len(R['rust'])}／{len(R['cpp'])}／{len(R['c'])} 个，" + ("**逐个相同**" if ok else "**有异**"))
sys.exit(0 if ok else 1)
PYX
then :; else BAD=1; fi
echo ""
echo "── 三 · 内查（器所能判者，逐条）──"
if python3 内查.py > "$T/内查.txt" 2>&1; then
    tail -3 "$T/内查.txt" | sed 's/^/  /'
else
    echo "  ❗ 内查**有不合**："
    grep '❗' "$T/内查.txt" | sed 's/^/     /' | head -20
    tail -3 "$T/内查.txt" | sed 's/^/  /'
    BAD=1
fi

echo ""
echo "════════════════════════════════════════════════════════════════"
if [ "$BAD" = 0 ]; then
    echo "  ── ✅ 望天 · 总复跑毕，尽合 ──"
    echo "  〔此印之限·自源不作证〕四版皆本观所写，故此只得**自洽印**，非公信印。"
    echo "    真外源只二：一曰自然（见 本紀朔·天文外证.py · NASA 月相表），"
    echo "    二曰独立外人（**尚无**）。**此事照实书于此，不以四版全同充公信。**"
else
    echo "  ── ❗ 望天 · 总复跑毕，**有异**（见上）──"
fi
echo "════════════════════════════════════════════════════════════════"
exit $BAD
