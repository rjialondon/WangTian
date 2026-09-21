# -*- coding: utf-8 -*-
"""内查 —— 纸与码、纸与纸、纸与实跑，齐否。

〔缘起·0920 人令〕三轮内修，所得之病同一个形：**都不是算错，是「甲改了、乙没跟」**。
  一轮 码改距算而册未跟 · 二轮 立新靶而说明纸未跟 · 三轮 改 tsv 之注而器生之纸未跟。
  **此类病对拍照不出** —— 对拍只比四版之间齐不齐，不比纸与码齐不齐。
  故立此器：凡机器能判者，逐条自查；判不了者**不写进来冒充检查**。

〔只做机器能判者〕本器不判文义、不判读法、不判该不该勘。
  它只问四件：器生之纸与其源齐否 · 同物之件真同物否 · 纸中所引之件在否 ·
  纸上所载之数与实跑之数合否。

〔用法〕python3 内查.py　　　　　（列诸条之合否，末行总判）
       python3 内查.py --详　（并列不合之详）
退出码 0 谓全合。
"""
import os, sys, io, re, json, hashlib, contextlib, subprocess, importlib.util as u

详 = "--详" in sys.argv
此 = os.path.dirname(os.path.abspath(__file__))

def 寻根():
    """本件可居本支之根，亦可居主枝之 观星台/望天 下 —— 逐级上寻其所须。"""
    d = 此
    for _ in range(6):
        if os.path.exists(os.path.join(d, "歷經原文.tsv")): return d
        d = os.path.dirname(d)
    return 此
根 = 寻根()
P = lambda *a: os.path.join(根, *a)
md5 = lambda b: hashlib.md5(b if isinstance(b, bytes) else b.encode()).hexdigest()
读 = lambda p: open(p, encoding="utf-8").read()

出 = []          # (合否, 条, 详)
def 记(ok, 条, 详文=""): 出.append((ok, 条, 详文))

def 跑(脚, *参):
    """跑一件，返其 stdout（stderr 另返）"""
    r = subprocess.run([sys.executable, P(脚), *参], capture_output=True, cwd=根)
    return r.stdout.decode("utf-8", "replace"), r.stderr.decode("utf-8", "replace")

# ═══ 一 · 器生之纸与其源齐否 ═══════════════════════════════════
# 〔0920 三轮所栽〕改 歷經·术码对照.tsv 之注而四版对照纸未重生，tsv 言新而纸言旧。
for v in ("py", "cpp", "c", "rust"):
    仓 = P(f"授时历{v}", "歷經原文·对照.md")
    if not os.path.exists(仓): 记(False, f"器生·{v} 对照纸", "仓中无此纸"); continue
    生, err = 跑("歷經·对照纸·生.py", v)
    if not 生.strip(): 记(False, f"器生·{v} 对照纸", f"生纸之器无输出：{err.strip()[:80]}"); continue
    a, b = md5(生), md5(读(仓))
    记(a == b, f"器生·{v} 对照纸与源齐",
       f"生 {a[:8]} / 仓 {b[:8]} —— 须 `python3 歷經·对照纸·生.py {v} > 授时历{v}/歷經原文·对照.md`")

# 三行对照纸（古文·白话·码 同页）—— 同属器生之纸，同须随源重生
for v in ("py", "cpp", "c", "rust"):
    仓 = P(f"三行对照纸·{v}.md")
    生, err = 跑("三行·纸·生.py", v)
    if not os.path.exists(仓):
        # 某版尚未镜入三行者，其纸块数为零，不强求立纸（铺设之期如此）
        import re as _re
        if 生 and _re.search(r"三行块 \*\*0\*\*", 生): continue
        记(False, f"器生·{v} 三行对照纸", "仓中无此纸而其块不为零"); continue
    a, b = md5(生), md5(读(仓))
    记(a == b, f"器生·{v} 三行对照纸与源齐",
       f"生 {a[:8]} / 仓 {b[:8]} —— 须 `python3 三行·纸·生.py {v} > 三行对照纸·{v}.md`")

# ═══ 二 · 号称同物之件，真同物否 ═════════════════════════════
同物 = [("自解之词·册.md",
         ["自解之词·册.md"] + [f"授时历{v}/自解之词·册.md" for v in ("py","cpp","c","rust")])]
for 名, ps in 同物:
    有 = [p for p in ps if os.path.exists(P(p))]
    ms = {md5(读(P(p))) for p in 有}
    记(len(ms) == 1 and len(有) == len(ps), f"同物·{名}（{len(有)}/{len(ps)} 处）",
       f"得 {len(ms)} 个不同之值" if len(ms) != 1 else "")

# ═══ 三 · 纸中所引之件，在否 ═══════════════════════════════════
有件 = set()
for dp, _, fs in os.walk(根):
    if os.sep + ".git" in dp: continue
    for f in fs: 有件.add(os.path.relpath(os.path.join(dp, f), 根))
基名 = {os.path.basename(x) for x in 有件}
引 = re.compile(r'`([^`\s]+\.(?:py|md|tsv|txt|c|h|rs|hpp|cpp))`')
# 〔免·须书其由〕长红之验等于无验，故凡已判明非病者，具名免之，并书其由。
#   免一条即是一条判断，故必留名 —— 不得以「忽略」了之。
免 = {
  "數表.h/.c": "係一处简写（谓 數表.h 与 數表.c 二件），非一件之名。",
  "观星台/中医祖胚/五行·道机解.md": "在主枝而本支不携 —— 本支只携授時歷所须之锚，非携全观。"
    "（件中已就地标明。）",
  "观星台/望天/十二星次.md": "主枝之路；本支中该件居根。二处皆有其身，非缺。",
  "观星台/十二星次.md": "迁位之前之旧路，係来时路之记，非现役之引。",
  "引文待判·回执.txt": "0921 逐条判毕，已改名 引文·回执.txt（不复「待判」）。",
  # 〔0921 補三条〕说明·望天分支.md 之〔自劾其三〕举主枝诸件为例，
  #   言「main 之树被换成望天根布局時，此等件自 HEAD 消失」——
  #   **係举例而非援引**：它们本在主枝，本支不携（与 五行·道机解.md 同理）。
  "CLAUDE.md": "主枝之件，本支不携。此处係〔自劾其三〕举例言其曾自 HEAD 消失，非援引。",
  "周易本义-道观正本.md": "同上 —— 藏经阁最高锚点，举例言之；本支所携之锚在 藏经阁/房/礼部/。",
  "山门.md": "同上，主枝之件，举例而已。",
}
缺 = []
for p in sorted(有件):
    if p.startswith("藏经阁" + os.sep) or not p.endswith((".md", ".py", ".txt")): continue
    try: t = 读(P(p))
    except Exception: continue
    for m in 引.finditer(t):
        r = m.group(1)
        if r in 有件 or os.path.basename(r) in 基名: continue
        if r.startswith("藏经阁") or r in 免: continue
        缺.append(f"{p} → {r}")
记(not 缺, f"引件皆在（扫 {len(有件)} 件 · 具名免 {len(免)} 条）", "；".join(缺[:6]))
if 免 and 详:
    for k, v in 免.items(): print(f"       〔免〕{k} —— {v}")

# ═══ 四 · 纸上所载之数，与实跑合否 ═══════════════════════════
载 = {}
回执 = P("四版对拍回执·0920.txt")
if os.path.exists(回执):
    t = 读(回执)
    for k, pat in (("主对拍", r'主対拍[^\n]*?\n(?:\s+\w+\s+([0-9a-f]{32})\s*\n)'),
                   ("補拍",  r'補拍[^\n]*?\n(?:\s+\w+\s+([0-9a-f]{32})\s*\n)')):
        m = re.search(pat, t)
        if m: 载[k] = m.group(1)
    for k in ("主对拍", "補拍"):
        if k not in 载:
            ms = re.findall(r'\b([0-9a-f]{32})\b', t)
            if ms: 载.setdefault("主对拍", ms[0]); 载.setdefault("補拍", ms[4] if len(ms) > 4 else ms[-1])

# 主对拍（py 侧之器）
gen = P("授时历cpp", "对拍·取py.py")
if os.path.exists(gen):
    o, e = 跑(os.path.relpath(gen, 根))
    if o.strip():
        实 = md5("\n".join(sorted(o.splitlines())) + "\n")
        实2 = md5(subprocess.run(["sort"], input=o.encode(), capture_output=True).stdout)
        记(实2 == 载.get("主对拍"), "实跑·主对拍 md5 合纸所载",
           f"实 {实2[:12]} / 纸 {str(载.get('主对拍'))[:12]}")
# 補拍
if os.path.exists(P("補拍·取py.py")):
    o, e = 跑("補拍·取py.py")
    if o.strip():
        记(md5(o) == 载.get("補拍"), "实跑·補拍 md5 合纸所载",
           f"实 {md5(o)[:12]} / 纸 {str(载.get('補拍'))[:12]}")

# 歷經九十三术
o, e = 跑("歷經原文·取.py")
m = re.search(r'共 (\d+) 术\t有损字者 (\d+) 术', e)
if m: 记(m.group(1) == "93" and m.group(2) == "0", f"实跑·歷經 {m.group(1)} 术·损字 {m.group(2)}")
else: 记(False, "实跑·歷經原文·取", (e.strip() or "无输出")[:80])

# 本紀朔：正文·考證·夾注·净靶
o, e = 跑("本紀朔·取.py")
m = re.search(r'本紀正文 (\d+) 条 · 卷末考證 (\d+) 条 · 正文中夾注 (\d+) 条', e)
if m:
    记(m.group(3) == "0", f"实跑·本紀朔 正文{m.group(1)}·考證{m.group(2)}·夾注{m.group(3)}",
       "夾注非零 —— 若真有，须查；0919 之「第四层」係幻影，见 本紀朔·夾注.tsv")
else: 记(False, "实跑·本紀朔·取", (e.strip() or "无输出")[:80])
o, e = 跑("本紀朔·取.py", "--净")
m = re.search(r'余 (\d+) 条', o)
if m:
    仓净 = P("本紀朔·净靶.tsv")
    n仓 = sum(1 for l in 读(仓净).splitlines() if l and l[0].isdigit()) if os.path.exists(仓净) else -1
    记(int(m.group(1)) == n仓, f"净靶 实跑{m.group(1)} 合仓中{n仓}")

# ═══ 五 · 已撤之说，有无脱离存拙之标而复现 ═════════════════════
# 〔判法·启发式〕已撤之语本当只见于存拙之记；若其近旁（前後四百字）无撤／存拙／旧／已过
#   之标，即疑其复现为现役之说。**此条係疑，非断** —— 报之待人过目。
撤语 = {"两侧判然分开": "0920 撤（反证侧 1/56 係年名错位之空数）",
        "進朔之法，四版皆未落": "0920 撤（進朔施之反坏，元史已废）",
        "正文中嵌着": "0920 撤（第四层係幻影）"}
标 = re.compile(r'撤|存拙|旧|已过|前说|初版|初稿|曾')
疑 = []
for p in sorted(有件):
    if p.startswith("藏经阁" + os.sep) or not p.endswith((".md", ".py", ".txt", ".tsv")): continue
    try: t = 读(P(p))
    except Exception: continue
    for k, why in 撤语.items():
        for m in re.finditer(re.escape(k), t):
            近 = t[max(0, m.start()-400): m.end()+400]
            if not 标.search(近): 疑.append(f"{p}：「{k}」（{why}）")
记(not 疑, "已撤之说无脱标复现（疑，非断）", "；".join(疑[:6]))

# ═══ 十三 · 三行制之〔原〕逐字合正本否 ═══════════════════════════
# 〔此条所验者〕三行制（码／〔原〕／〔白〕）之中，**〔原〕可机验，〔白〕不可**。
#   〔原〕逐字比对 藏经阁/房/礼部/元史.md 之该行，标点两侧同去（标点係点校层）。
#   〔白〕係地所拟今语，属後世解释层，本器只验其在否，**不验其对否** ——
#   白话之对错留给读者自断，这正是三行制之用，不可由自家之器代判。
_r = subprocess.run([sys.executable, P("三行·查.py")], capture_output=True, cwd=根)
_o = _r.stdout.decode("utf-8", "replace")
_n = sum(int(m) for m in re.findall(r"三行\s+(\d+) 处", _o))
记(_r.returncode == 0, f"三行制〔原〕逐字合元史正本（今 {_n} 处）", _o.strip()[-400:])

# ═══ 十四 · 夾注劈处皆行断所致否 ════════════════════════════════
# 〔不验则有二险〕一係外来读者疑本观转录有失（此形最像抄漏）；
#   二係本观以一个顺口的解释掩了一处真分歧。故逐处求其在正本之实证：
#   前半须正是某行之末、後半须正是次行之首；**不得证者留疑，不得并入**。
_r = subprocess.run([sys.executable, P("夾注劈处·查.py")], capture_output=True, cwd=根)
_o = _r.stdout.decode("utf-8", "replace")
_m = re.search(r"行断所致（正本有据）(\d+)\S*\s*留疑 (\d+)", _o)
记(_r.returncode == 0,
   f"夾注劈处皆行断所致（{_m.group(1) if _m else '?'} 处有据，留疑 {_m.group(2) if _m else '?'}）",
   _o.strip()[-400:])

# ═══ 十五 · 四版皆编译得过、跑得动、对拍仍同 ════════════════════
# 〔0920 栽一次·此条之由〕铺三行时，六处替换把函数收尾之「}」连同原文一并换掉，
#   **rust 编译不过** —— 而前十四条无一条会编译代码，故坏码一路绿灯进了仓。
#   （更坏的是：手上那行「❗输出有变」地已看见，仍往下落库。**看见红仍走，比没有红更险。**）
#   此条一并堵三样：编译得过否 · 跑得动否 · 四版对拍 md5 仍同否。
import tempfile as _tf, hashlib as _h
_d = _tf.mkdtemp()
_造 = [("c",    ["cc", "-std=c99", "-O2", "主.c", "授時歷.c", "數表.c", "-o", _d+"/歷c", "-lm"]),
       ("cpp",  ["c++", "-std=c++17", "-O2", "授時歷.cpp", "-o", _d+"/歷x"]),
       ("rust", ["rustc", "--edition", "2021", "-O", "主.rs", "-o", _d+"/歷r"])]
_坏, _印 = [], {}
for _v, _cmd in _造:
    _r = subprocess.run(_cmd, capture_output=True, cwd=os.path.join(根, f"授时历{_v}"))
    if _r.returncode:
        _坏.append(f"{_v} **编译不过**：" + _r.stderr.decode("utf-8","replace").strip()[-160:])
        continue
    _b = _cmd[_cmd.index("-o")+1]
    _q = subprocess.run([_b, "--对拍"], capture_output=True)
    if _q.returncode:
        _坏.append(f"{_v} 跑不动（退码 {_q.returncode}）"); continue
    # 须与纸上所载之法逐字同：`--对拍 | sort | md5`（行各带其换行，全体一次取印）
    _印[_v] = _h.md5(b"".join(sorted(_q.stdout.splitlines(keepends=True)))).hexdigest()
if len(set(_印.values())) > 1:
    _坏.append("三版对拍 md5 不一：" + "　".join(f"{k}={v[:8]}" for k, v in _印.items()))
# 〔纸与码相扣〕靶不由本器自定，取自 说明·望天分支.md 所载之数 —— 纸改而码未改，或
#   码改而纸未改，此条皆红。**此正是本器之本分。**
_纸 = open(P("说明·望天分支.md"), encoding="utf-8").read()
_靶 = re.findall(r"\b([0-9a-f]{32})\b", _纸)
if _印 and _靶 and list(_印.values())[0] not in _靶:
    _坏.append(f"对拍 md5 {list(_印.values())[0]} 不在 说明·望天分支.md 所载之列（纸载 {_靶[0][:8]}…）")
记(not _坏, f"四版编译·实跑·对拍合纸（{'／'.join(sorted(_印))} md5 {list(_印.values())[0][:8] if _印 else '?'}）",
   "；".join(_坏)[:400])

# ═══ 十六 · 诸率哑者之census是否配得上当下之码 ══════════════════
# 〔此条不重跑变异（六十八次重编太慢），只核回执之码印〕
#   码一变而未重验，此条即红 —— **哑者之名单最怕陈旧**：
#   旧单说某率是哑的，而今码已把它接进输出；或旧单没它，而今码把它旁落了。
#   两者皆令读者以为自己知道何处不可信，其实不知。重验：python3 诸率·哑者·验.py
_r = subprocess.run([sys.executable, P("诸率·哑者·验.py"), "--核"], capture_output=True, cwd=根)
记(_r.returncode == 0, "诸率哑者回执配得上当下之码",
   _r.stdout.decode("utf-8", "replace").strip()[-300:])

# ═══ 廿一 · 数学式与本码逐点合否 ════════════════════════════════
# 〔此条所验者〕三行制之中〔白〕不可机验，而**〔式〕可验** ——
#   一条式子能拿去跑。每式于其变量之域内随机取点二百，两边各算，比其相对差。
#   **式不合码，必是式错或码错，二者必有一错**；器不替人判其谁错。
_r = subprocess.run([sys.executable, P("式·验.py")], capture_output=True, cwd=根)
_o = _r.stdout.decode("utf-8", "replace")
_m = re.search(r"── (\d+)／(\d+) 合", _o)
记(_r.returncode == 0, f"数学式逐点合本码（{_m.group(1) if _m else '?'}／{_m.group(2) if _m else '?'}）",
   _o.strip()[-400:])

# ═══ 廿二 · 諸率关系之数未悄然改否 ══════════════════════════════
# 〔此条所验者〕諸率相搭所得之精确关系，其数应随諸率而定。
#   **数一变而回执未跟，即是某率被动过而无人知** —— 此条专断此事。
#   〔此器之限已写在其纸头：元史于諸率每率只给一个数，一条推导不写，
#     故所得关系正文一概「未言」；**「未言」不等于「隐藏」，更不等于「发现」**。
#     三十七率相搭得九十四条，**其中必有算术偶合**（刻法 ＝ 歲差 × 8 即其一），
#     器找得出关系，**分不出哪条有意义**。〕
_r = subprocess.run([sys.executable, P("諸率·关系·搜.py")], capture_output=True, cwd=根)
_o = _r.stdout.decode("utf-8", "replace")
_m = re.search(r"关系 (\d+) 条皆精确", _o)
_载 = re.search(r"关系 (\d+) 条皆精确", 读(P("諸率关系回执.txt")))
记(bool(_m) and bool(_载) and _m.group(1) == _载.group(1),
   f"諸率关系之数合回执（{_m.group(1) if _m else '?'} 条）",
   f"今 {_m.group(1) if _m else '?'} ／ 回执 {_载.group(1) if _载 else '?'}"
   f" —— 须 `python3 諸率·关系·搜.py --全 > 諸率关系回执.txt`")

# ═══ 廿三 · 骨與肉之量，其源未悄然动否 ══════════════════════════
# 〔此条所验者〕骨肉之量全由「诸率之值 ＋ 各表之长」定，故只核其印。
#   **源一动而回执未跟，即是諸率或数表被动过而无人知。**
#   〔何以不重跑〕重跑贪心求最小生成集须两分钟余，而内查当随时可跑 ——
#     **器慢到没人肯跑，与没有这个器，是一回事。**
#   〔此器所不能量者已写在其纸头：「优雅」半在结构之简、半在结构管住了多少现象，
#     後者不量；不齐之目八条只列不判。〕
_r = subprocess.run([sys.executable, P("骨與肉·量.py"), "--核"], capture_output=True, cwd=根)
记(_r.returncode == 0, "骨與肉之量，其源未动",
   _r.stdout.decode("utf-8", "replace").strip()[-200:])

# ═══ 廿四 · 三行对照纸之当有之节，真在否 ═════════════════════════
# 〔0920 栽一次·此条之由〕〇之二「骨架」一节係自回执抽出，而抽取之正则写错
#   （回执作「**必须实测给定者 12 个**」而式作「必须实测给定者 **12 个**」），
#   **该节整段未出，而纸照生、内查照绿** —— 因生纸与存纸同缺此段，比不出来。
#   **此係今日第七次「悄悄没验到而报绿」。** 故立此条：不比生与存，**直核纸中当有之节真在否**，
#   并核其所载之数与回执相符。
# 〔0920 人裁後增〕头部改为两轴之说（层／级）＋名之所自，故当有之节随之而增。
_节 = ["读者须知", "轴一", "轴二", "名之所自", "本纸不敢说的",
       "〇之一 · 算子", "〇之一之附", "〇之二 · 骨架", "七門", "骨與肉",
       "术之為子", "不齐之目", "本纸所不能量者"]
_纸回 = 读(P("骨與肉回执.txt"))
_骨 = re.search(r"\*\*必须实测给定者 (\d+) 个\*\*", _纸回)
_肉 = re.search(r"实测表 \*\*(\d+) 张，共 (\d+) 项\*\*", _纸回)
for v in ("py", "cpp", "c", "rust"):
    q = P(f"三行对照纸·{v}.md")
    if not os.path.exists(q): continue
    t = 读(q); 缺 = [x for x in _节 if x not in t]
    异 = []
    if _骨 and f"必须实测给定者 {_骨.group(1)} 个" not in t: 异.append("骨数不合回执")
    if _肉 and f"{_肉.group(1)} 张，共 {_肉.group(2)} 项" not in t: 异.append("肉数不合回执")
    记(not 缺 and not 异, f"三行对照纸·{v} 当有之节真在",
       ("缺节：" + "／".join(缺) if 缺 else "") + ("　" + "／".join(异) if 异 else ""))

# ═══ 廿五 · 式之覆盖未悄然退否 ═════════════════════════════════
# 〔此条所验者〕九十三术几术有式。**此数只可进不可退** ——
#   退而无人知，则〇之二之纸上仍旧说「七章全毕」，而实已缺。
#   〔0920 已到 93/93；此後若有术之式被删、或其行号被改而落不到术上，此条即红。〕
_r = subprocess.run([sys.executable, P("式·验.py")], capture_output=True, cwd=根)
_o = _r.stdout.decode("utf-8", "replace")
_m = re.search(r"覆盖 \*\*(\d+)／(\d+) 术\*\*", _o)
记(bool(_m) and _m.group(1) == _m.group(2),
   f"式之覆盖（{_m.group(1) if _m else '?'}／{_m.group(2) if _m else '?'} 术）",
   f"尚有术无式 —— 见 `python3 式·验.py`")

# ═══ 廿六 · 术之為子之数合回执否 ═══════════════════════════════
# 〔此条所验者〕九十三术之中几术兼为零件。**此数由本码之调用自数** ——
#   码之相唤一变而回执未跟，则〇之二之纸上所列之中层已旧。
#   〔此层係读法之产物非原文之明言，故只核其数未悄然变，不判其是非。〕
_r = subprocess.run([sys.executable, P("术之為子·数.py")], capture_output=True, cwd=根)
_o = _r.stdout.decode("utf-8", "replace")
_m = re.search(r"兼为零件者 (\d+) 术", _o)
_z = re.search(r"兼为零件者 (\d+) 术", 读(P("术之為子回执.txt")))
记(bool(_m) and bool(_z) and _m.group(1) == _z.group(1),
   f"术之為子合回执（{_m.group(1) if _m else '?'} 术）",
   f"今 {_m.group(1) if _m else '?'} ／ 回执 {_z.group(1) if _z else '?'}"
   f" —— 须 `python3 术之為子·数.py > 术之為子回执.txt`")

# ═══ 廿七 · 四版之默认输出，其结论须同（**对拍照不出者**）═════════
# 〔0920 交付前自查所栽·此条之由〕冬至四十八事之靶，py 于 0920 已译曆議之年名（＋1），
#   **而 rust／cpp／c 三版未跟** —— 三版皆报「48 事无一合，平均差 523.63 刻」，
#   而 py 报「日辰全合」。**二者直接打架，而对拍全绿**：
#   **对拍所比者係 `--对拍` 之 TSV，此靶在默认输出之内，不在其中。**
#   故立此条：比三版默认输出之**结论性数字**（自洽之条名 · 冬至靶之计数），须尽同。
import tempfile as _t2
_d2 = _t2.mkdtemp()
_造2 = [("c", ["cc","-std=c99","-O2","主.c","授時歷.c","數表.c","-o",_d2+"/c","-lm"]),
        ("cpp", ["c++","-std=c++17","-O2","授時歷.cpp","-o",_d2+"/x"]),
        ("rust", ["rustc","--edition","2021","-O","主.rs","-o",_d2+"/r"])]
_出2, _坏2 = {}, []
for _v, _cmd in _造2:
    _rr = subprocess.run(_cmd, capture_output=True, cwd=os.path.join(根, f"授时历{_v}"))
    if _rr.returncode: _坏2.append(f"{_v} 编译不过"); continue
    _b = _cmd[_cmd.index("-o")+1]
    _t = subprocess.run([_b], capture_output=True, cwd=os.path.join(根, f"授时历{_v}")
                        ).stdout.decode("utf-8","replace")
    _条 = tuple(sorted(re.sub(r"\s+"," ",m.group(1)).strip()
                       for m in re.finditer(r"[✅❗]\s+(.+?)\s+载", _t)))
    _冬 = re.search(r"日辰合且刻差<0\.5：(\d+)　日辰合且刻差≤3：(\d+)　其余：(\d+)", _t)
    _出2[_v] = (_条, _冬.groups() if _冬 else None)
if len({x[0] for x in _出2.values()}) > 1:
    _全 = set().union(*[set(x[0]) for x in _出2.values()])
    for _v, x in _出2.items():
        _缺 = sorted(_全 - set(x[0]))
        if _缺: _坏2.append(f"{_v} 缺自洽之条 {len(_缺)}：" + "／".join(_缺)[:90])
if len({x[1] for x in _出2.values()}) > 1:
    _坏2.append("三版冬至靶之计数不一：" + "　".join(f"{v}={x[1]}" for v, x in _出2.items()))
记(not _坏2, f"四版默认输出之结论同（自洽 {len(list(_出2.values())[0][0]) if _出2 else '?'} 条·"
            f"冬至靶 {list(_出2.values())[0][1] if _出2 else '?'}）", "；".join(_坏2)[:400])

# ═══ 廿八 · 交付清单与其源齐否 ═══════════════════════════════════
# 〔此条所验者〕交付清单係自各源自数而成（歷經原文·式·校记·术码对照·四版之码）。
#   **改源而不重生此单，则单言旧而源言新** —— 清单一旦与实物不符，
#   **比没有清单更坏**：人据之以为某处已有，而实无。
_生, _err = 跑("交付清单·生.py")
if not _生.strip():
    记(False, "交付清单与源齐", f"生单之器无输出：{_err.strip()[:100]}")
else:
    _a, _b = md5(_生), md5(读(P("交付清单.md")))
    记(_a == _b, "交付清单与源齐",
       f"生 {_a[:8]} / 仓 {_b[:8]} —— 须 `python3 交付清单·生.py > 交付清单.md`")

# ═══ 廿九 · rust 头部之「歷經九十三术·總目」与源齐否 ═══════════════
# 〔此条所立之由 · 0920〕「八十六术」这个数曾手抄入十五处而无一处随源改，
#   内查 31 条无一条会红 —— 因它们**一致地陈**。今此目立于 rust 头部，
#   若无一条器去问它，明日它就是第十六处。故立此条：
#   **目由器生，器跑一遍与仓中所存比对** —— 术名改、码名改、术增术减，此条皆红。
_目, _err = 跑("術目·生.py")
if not _目.strip():
    记(False, "rust 頭部術目与源齐", f"生目之器无输出：{_err.strip()[:100]}")
else:
    _rs = 读(P("授时历rust/授時歷.rs"))
    _头 = "//  ╔"
    _尾 = "//    改码之後重跑 `python3 術目·生.py --插rust` 即可，其判不隨手而動。"
    if _头 not in _rs or _尾 not in _rs:
        记(False, "rust 頭部術目与源齐", "rust 头部未见此目 —— 须 `python3 術目·生.py --插rust`")
    else:
        _有 = _rs[_rs.index(_头): _rs.index(_尾) + len(_尾)]
        _a, _b = md5(_目.strip()), md5(_有.strip())
        记(_a == _b, "rust 頭部術目与源齐",
           f"生 {_a[:8]} / 码中 {_b[:8]} —— 须 `python3 術目·生.py --插rust`")

# ═══ 三十 · 四版卷首之行有无在文中再现 ═══════════════════════════
# 〔此条所立之由 · 0920〕重排把 rust 卷首抄了两遍而 rust 不报错。当时
#   「全文非空行集合之差」那一关**确实报了**（增者中列着 `#![allow(…` 与
#   「═══ 諸率 ═══」），**是我把那张单子整个当作「皆本次所立之章标」掠过去了**。
#   故立此条：不靠人眼扫单，器径自判 —— **卷首之行不得在文中再现**。
#   此器已以昨日未修之 rust 试过，红，退码 1 —— **能照出病，其绿方作数**。
_q, _err = 跑("卷首重出·查.py")
_m = re.search(r"── (\d+)／(\d+) 版无卷首重出 ──", _q)
if not _m:
    记(False, "四版卷首无重出", f"查器无输出：{(_err or _q).strip()[:100]}")
else:
    记(_m.group(1) == _m.group(2), "四版卷首无重出",
       f"{_m.group(1)}／{_m.group(2)} 版 —— 须 `python3 卷首重出·查.py` 看其详")

# ═══ 三一 · 函首之引逐字合正本（引文·查）═══════════════════════
# 〔此条所立之由 · 0921〕铺注第八行逮着「曰／日」一字：正本作「距所求**曰**午中」，
#   而四版函首之引皆写作「日」—— **悄悄改了一个字**。何以无人问它：
#   三行·查 只验〔原 NNNNN〕之行，**函首之引从来不在任何器之验域**。
#   立 引文·查 首跑 239 处不合 59；逐条眼验，真病二十余处皆已改正，
#   余八种十四条係「非援引正本」者（本观之语·例句·表列名·撮举之靶名），具名免之。
#   今 214／214 合，故挂入内查。**引錯一字与算错一步，于读者同等要紧。**
_引, _err = 跑("引文·查.py")
_m = re.search(r"── (\d+)／(\d+) 合 ──", _引)
if not _m:
    记(False, "函首之引逐字合正本", f"查器无输出：{(_err or _引).strip()[:100]}")
else:
    记(_m.group(1) == _m.group(2), "函首之引逐字合正本",
       f"{_m.group(1)}／{_m.group(2)} —— 须 `python3 引文·查.py` 看其详")

# ═══ 三二 · 量之名録与源齐否 ═══════════════════════════════════
# 〔此条所立之由 · 0921〕0920 人问「依赖关系很松散哟」，一查乃知此前所量者是
#   「唤」不是「倚」—— 元史之术多作「**置**某某」，那個「某某」由唤者遞入，
#   走参数不走调用，唤之图照不出。故立 量之名録：**某量係某术所產**。
#   此録係器自四版之实际调用点学得，**非元史明文**；改码即改此録，故须与源齐。
_録, _err = 跑("量之名録·生.py")
if not _録.strip():
    记(False, "量之名録与源齐", f"生録之器无输出：{_err.strip()[:100]}")
else:
    _a, _b = md5(_録), md5(读(P("量之名録.md")))
    记(_a == _b, "量之名録与源齐",
       f"生 {_a[:8]} / 仓 {_b[:8]} —— 须 `python3 量之名録·生.py > 量之名録.md`")

# ═══ 三三 · 算語之校与源齐否（算語·校）═══════════════════════════
# 〔此条所立之由 · 0921 人问〕人曰：「你去看一下当时的算术的术语，
#   感觉应该是当时市面上通用的语法。」—— 以算經十部校之，果然：
#   「如…而一」九章 92 见·張丘建 81·緝古 85·数书九章 112；
#   本观旧判「丁·本观所造」之二子（滿去·號）**皆非自造** ——
#   数书九章「以右定母滿去左行之子」· 九章正負術「同名相除，異名相益」。
#   **今丁等归零。** 此校既立，算子表之「他書之證」一栏即随算書而动，故须与源齐。
_算, _err = 跑("算語·校.py")
if not _算.strip():
    记(False, "算語之校与源齐", f"校器无输出：{_err.strip()[:100]}")
else:
    _a, _b = md5(_算), md5(读(P("算語·回执.txt")))
    记(_a == _b, "算語之校与源齐",
       f"生 {_a[:8]} / 仓 {_b[:8]} —— 须 `python3 算語·校.py > 算語·回执.txt`")

# ═══ 三四 · 码中之〔式〕与 歷經·式.tsv 齐否 ═════════════════════
# 〔此条所立之由 · 0921 人问〕人问「每个部件内，有原文·公式·白话·代码·句注 ——
#   是这个样子么？」一核乃知**不是**：码内只有〔原〕〔白〕与码，
#   **式在 歷經·式.tsv 一件之中，不在码内**。今立 式·插.py 补之。
#   **式之源仍只一处（TSV）**，码中之式由器所生；故二处永不相歧 —— 此条验之。
_插, _err = 跑("式·插.py", "--rust", "--示")
_rs = 读(P("授时历rust/授時歷.rs"))
_今 = [l for l in _rs.split("\n") if "〔式〕" in l]
_生 = [l for l in _插.split("\n") if "〔式〕" in l]
if not _生:
    记(False, "码中之〔式〕与 TSV 齐", f"插器无输出：{(_err or _插).strip()[:100]}")
else:
    记(len(_今) == len(_生), "码中之〔式〕与 TSV 齐",
       f"码中 {len(_今)} 条 / TSV 生 {len(_生)} 条 —— 须 `python3 式·插.py --rust`")

# ═══ 三五 · rust 头部之「式之總目」与 TSV 齐否 ═══════════════════
# 〔此条所立之由 · 0921 人问「要不要把公式做头部的注释」〕
#   式已各在其术之函内；头部再立一「式之總目」，令治算者不读一句古文即可径看。
#   **二处同源（歷經·式.tsv）**，故其数须齐：目中之式数 ＝ TSV 之式数。
import re as _re
_m目 = _re.search(r"歷經 (\d+) 式 · 總目", _rs)
_n式 = sum(1 for l in open(P("歷經·式.tsv"), encoding="utf-8")
           if not l.startswith("#") and l.split("\t")[0].strip().isdigit())
if not _m目:
    记(False, "rust 头部之式之總目在否", "头部未见「式之總目」—— 须 `python3 式·插.py --rust --目`")
else:
    记(int(_m目.group(1)) == _n式, "rust 头部之式之總目与 TSV 齐",
       f"目载 {_m目.group(1)} 式 / TSV {_n式} 式 —— 须 `python3 式·插.py --rust --目`")

# ═══ 三六 · 一术函之内，〔經〕〔式〕二层齐否（五层·查）════════════
# 〔此条所立之由 · 0921 人核「rust 还缺不缺什么」〕一查乃知：
#   91 术函之中，〔式〕只 59 ·〔經〕只 40 —— **「五层并陈」係头部导读所许，
#   而码中远未齐**。今立 式·插.py（式→术→函 三段直对）与 經·插.py（术文逐字），
#   二层皆补至 91／91。此条验其不复失。
#   〔〔原〕〔白〕係手铺之活，器不能代，故此条不验之 —— 其缺列于 铺注·清单.md〈余九函〉。〕
_五, _err = 跑("五层·查.py")
if not _五.strip():
    记(False, "术函之〔經〕〔式〕二层齐", f"查器无输出：{(_err or _五).strip()[:100]}")
else:
    记("經·式 二层皆齐" in _五, "术函之〔經〕〔式〕二层齐",
       "须 `python3 經·插.py --rust` 与 `python3 式·插.py --rust --目`")

# ═══ 报 ═══════════════════════════════════════════════════════
W = "═" * 74
print(W); print("  内查 —— 纸与码、纸与纸、纸与实跑，齐否"); print(W)
print(f"  根：{根}\n")
坏 = 0
for ok, 条, d in 出:
    print(f"  {'✅' if ok else '❗'} {条}")
    if not ok:
        坏 += 1
        if d and (详 or True): print(f"       {d}")
print(f"\n  ── {len(出)-坏}／{len(出)} 合 ──")
if 坏:
    print("""
  〔此器之限〕它只判机器能判者 —— 器生之纸与源齐否 · 同物之件真同物否 ·
    引件在否 · 纸上之数与实跑合否 · 已撤之说有无脱标（此条係疑非断）。
    **它判不了文义、读法、该不该勘。** 那些仍须人查。""")
sys.exit(1 if 坏 else 0)
