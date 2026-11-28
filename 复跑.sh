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
# 〔所需〕rustc · c++ · cc · python3。缺其一者，该版之节自报「未验」而跳过，余节仍跑；
#   未验不计作合，亦不计作异——末尾单列。须 python3 之节（補拍·研究之数·内查）缺 python3 则皆未验。
#   内查须**完整标准库**之 python3（Debian 之 python3-minimal 无 shutil，不足），不全则内查未验。
# 〔用法〕sh 复跑.sh [--详] [--主阁 /路径/藏经阁]（参数透传内查）
# 〔退出码〕0 ＝ 已执行检查皆合；1 ＝ 有异；2 ＝ 四版无一实跑（缺器尽跳）——无所验，不得充合。
#   未验者（缺器·缺主阁）单列，不计作一致。
set -e
cd "$(dirname "$0")"
BAD=0
UNCHECKED=0
T="${TMPDIR:-/tmp}"

md5of() { md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1; }
has() { command -v "$1" >/dev/null 2>&1; }
tool_of() { case "$1" in rust) echo rustc;; cpp) echo c++;; c) echo cc;; py) echo python3;; esac; }
SKIPPED=""        # 因缺器而未验之版
skip() { SKIPPED="$SKIPPED $1"; UNCHECKED=1; }
skipped() { case " $SKIPPED " in *" $1 "*) return 0;; esac; return 1; }

echo "════════════════════════════════════════════════════════════════"
echo "  望天 · 总复跑　—— 授時歷四版"
echo "════════════════════════════════════════════════════════════════"

echo ""
echo "── 一 · 各版自验（各跑其目录内之 复跑.sh）──"
for V in rust cpp c py; do
    D="授时历$V"
    if [ ! -f "$D/复跑.sh" ]; then echo "  ❗ $V：无 $D/复跑.sh"; BAD=1; continue; fi
    if ! has "$(tool_of $V)"; then echo "  〔未验〕$V 版：本机无 $(tool_of $V)，跳过"; skip $V; continue; fi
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
Q=""
if has python3; then
    python3 验算/補拍·取py.py > "$T/補拍.py.txt"      # 败即止（set -e）——不以空出算印
    Q=$(md5of "$T/補拍.py.txt")
    if [ -z "$Q" ]; then echo "  ❗ 算印不成（本机无 md5 亦无 md5sum）"; BAD=1; Q="算印不成"; fi
fi
printf '  %-5s 主 %s  補 %s\n' py "${P:-—}" "${Q:-〔未验·无 python3〕}"
# 〔所比者〕仓中所存之印；其版若因缺器未验，则其印今次未经重生核对——只算「所存者同」，并明言之。
N=$(cat 授时历*/对拍印.txt 2>/dev/null | grep '^主对拍' | awk '{print $2}' | sort -u | wc -l | tr -d ' ')
M=$( { cat 授时历rust/对拍印.txt 授时历cpp/对拍印.txt 授时历c/对拍印.txt | grep '^補拍' | awk '{print $2}'; [ -n "$Q" ] && echo "$Q"; } | sort -u | wc -l | tr -d ' ')
if [ "$N" = 1 ]; then echo "  ✅ **四版主对拍同印**"; else echo "  ❗ **四版主对拍不同印**（异 $N 种）"; BAD=1; fi
if [ "$M" != 1 ]; then echo "  ❗ **補拍不同印**（异 $M 种）"; BAD=1
elif [ -n "$Q" ]; then echo "  ✅ **四版補拍同印**"
else echo "  〔未验〕py 之補拍：无 python3；余三版所存之補拍同印"; UNCHECKED=1; fi
[ -z "$SKIPPED" ] || echo "  〔未验〕以上之印，$SKIPPED 版者係仓中所存、今次未重生核对"

echo ""
echo "── 二之一 · 三版研究之数同否（研究四篇，rust／cpp／c 三版皆有）──"
echo "   〔只比其数之序列 —— 三版之排版折行本不同，比全文则必异，而异不在算〕"
if ! has python3; then echo "  〔未验〕无 python3，跳过"; UNCHECKED=1
elif python3 - <<'PYX'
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
: > "$T/内查.txt"
if ! has python3; then echo "  〔未验〕无 python3，内查跳过"; UNCHECKED=1
elif ! has rustc; then echo "  〔未验〕无 rustc（内查自召之），内查跳过"; UNCHECKED=1
elif ! python3 -c 'import shutil, tempfile, hashlib, subprocess, json' >/dev/null 2>&1; then
    echo "  〔未验〕python3 之标准库不全（如 Debian 之 python3-minimal 无 shutil），内查跳过 —— 请装完整之 python3"; UNCHECKED=1
elif python3 内查.py "$@" > "$T/内查.txt" 2>&1; then
    tail -3 "$T/内查.txt" | sed 's/^/  /'
else
    echo "  ❗ 内查**有不合**："
    grep '❗' "$T/内查.txt" | sed 's/^/     /' | head -20
    tail -3 "$T/内查.txt" | sed 's/^/  /'
    BAD=1
fi
if grep -q '^  〔未验〕' "$T/内查.txt"; then
    UNCHECKED=1
fi

echo ""
echo "════════════════════════════════════════════════════════════════"
NORUN=0; [ "$(echo $SKIPPED | wc -w | tr -d ' ')" = 4 ] && NORUN=1     # 四版无一实跑
if [ "$BAD" = 0 ] && [ "$NORUN" = 1 ]; then
    echo "  ── ❗ 望天 · 总复跑毕，**四版无一实跑**（rustc · c++ · cc · python3 皆缺）—— 无所验，不得充合 ──"
elif [ "$BAD" = 0 ]; then
    if [ "$UNCHECKED" = 0 ]; then
        echo "  ── ✅ 望天 · 总复跑毕，已执行检查皆合 ──"
    else
        echo "  ── 望天 · 总复跑毕，已执行检查皆合；仍有未验项 ──"
    fi
    echo "  〔此印之限·自源不作证〕四版皆本观所写，故此只得**自洽印**，非公信印。"
    echo "    真外源只二：一曰自然（见 本紀朔·天文外证.py · NASA 月相表），"
    echo "    二曰独立外人（**尚无**）。**此事照实书于此，不以四版全同充公信。**"
else
    echo "  ── ❗ 望天 · 总复跑毕，**有异**（见上）──"
fi
if [ "$UNCHECKED" = 1 ]; then
    grep '^  〔未验〕' "$T/内查.txt" || true
    [ -z "$SKIPPED" ] || echo "  〔未验〕缺器而跳过之版：$SKIPPED"
fi
echo "════════════════════════════════════════════════════════════════"
if [ "$BAD" = 0 ] && [ "$NORUN" = 1 ]; then exit 2; fi
exit $BAD
