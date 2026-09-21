# -*- coding: utf-8 -*-
"""展目·生 —— 卷末之《展之目》：**一条数，要多少链**

〔此目何用 · 0921 人令〕人语：「让看代码的人，能够明明白白知道，
  郭守敬某一条数，**如果想得，得受多少链条的变量，累计到一起，才能够得出来**。」

  码中之〔式〕係**元史之形**（极简）—— 元史之法，係**一术出一量、与之一名，
  下术直用其名**；九十三术即九十三个命名折叠点。其形至简，而其後所压之链极深。
  本目反其道而行：**把名一路拆回根，展到无可展**，令其深浅可见。

〔何以置于卷末而非卷首〕头部已有三目六百余行，读者未见一行码；
  而展之目係**回查之料**，须先识其名方用得上。又元史自身之**考證亦在卷末**，合其体例。

〔三事须分明 —— 免与元朝之认知错位〕每条展式皆书其据，分三等：
  **元史·名载** —— 关系已在其名（「半歲周」者歲周之半），读名即得
  **元史·逼得** —— 元史不言其式而载其数，由数必然推得（如 交差 ＝ 朔實 − 交終分）
  **本观所见** —— **元史直书其数而不言所自，此係本观之解**（如 恒星日度 ＝ 周天度 ＋ 1）
  —— 第三等**加粗标出**。展示可以展到极限，**而谁说的话必须分清**。

〔器自验〕每条展式，**以其根之数实算，与所载之率比**；不合即红。
  故此目之关系非人所断，係器所验。

用法：python3 展目·生.py            # 出目
      python3 展目·生.py --插rust   # 插入 授时历rust/授時歷.rs 之卷末（幂等）
"""
import os, re, sys, collections

根路 = os.path.dirname(os.path.abspath(__file__))
rs = os.path.join(根路, "授时历rust/授時歷.rs")

# ── 一·读率之展 ──
展 = []
for l in open(os.path.join(根路, "歷經·率之展.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    c = l.rstrip("\n").split("\t")
    if len(c) >= 4 and c[0].strip(): 展.append([x.strip() for x in c[:4]])
展名 = {c[0] for c in 展}

# ── 二·读诸率之值，验其展 ──
源 = open(rs, encoding="utf-8").read()
行 = 源.split("\n")
率值 = {}
for x in 行:
    m = re.match(r"pub const ([^\s:]+)\s*:\s*\w+\s*=\s*([-0-9._]+)\s*;", x)
    if m:
        try: 率值[m.group(1)] = float(m.group(2).replace("_", ""))
        except ValueError: pass
def 算(式):
    t = (式.replace("約(", "_約(").replace("·", "*").replace("−", "-").replace("＋", "+"))
    def _約(a, b): return a / b
    try: return eval(t, {"__builtins__": {}, "_約": _約}, dict(率值))
    except Exception: return None
# 〔0921〕有名在表而码中无其 `pub const` 者，二等：
#   ① 码中已径以其式算之（如 半象 ＝ 象限/2.0，本就不另立率）—— **此正是展之所欲**，非病；
#   ② 码中全无此量（如 歲差，元史自载其数而本码不用）—— 亦非病，其展只为示其所自。
#   故此等只记其「码中无率」，不计为不合。**不可因器读不到而报红 —— 红要留给真错。**
坏, 无率 = [], []
for 名, 式, 据, 由 in 展:
    v, w = 率值.get(名), 算(式)
    if v is None: 无率.append(名); continue
    if w is None or abs(v - w) > 1e-9: 坏.append((名, 式, v, w))

# ── 三·术之嵌与根（自码自算，同 術目·生 之法：去注而後求） ──
块, i = {}, 0
while i < len(行):
    m = re.match(r"^pub fn ([一-鿿\w]+)\s*[(<]", 行[i])
    if m:
        d, j, 开 = 0, i, False
        while j < len(行):
            t = re.sub(r"//.*", "", 行[j]); d += t.count("{") - t.count("}")
            if "{" in t: 开 = True
            if 开 and d <= 0: break
            j += 1
        块[m.group(1)] = "\n".join(行[i:j + 1]); i = j + 1
    else: i += 1
净 = {f: re.sub(r"//.*", "", t) for f, t in 块.items()}
全 = set(块)
唤 = {f: {g for g in 全 if g != f and
          re.search(r"(?<![一-鿿\w])" + re.escape(g) + r"\s*[(:]", 净[f])} for f in 全}
用率 = {f: {r for r in 率值 if
            re.search(r"(?<![一-鿿\w])" + re.escape(r) + r"(?![一-鿿\w])", 净[f])} for f in 全}
def 及(f, 见=None):
    见 = 见 if 见 is not None else set()
    if f in 见: return 见
    见.add(f)
    for g in sorted(唤.get(f, ())): 及(g, 见)
    return 见
def 归根(rs_):
    """率之集 → 其根之集（可展者一路展回）"""
    出, 待 = set(), list(rs_)
    while 待:
        r = 待.pop()
        if r in 展名:
            式 = next(c[1] for c in 展 if c[0] == r)
            待 += [x for x in re.findall(r"[一-鿿_][一-鿿\w]*", 式) if x != "約"]
        else: 出.add(r)
    return 出

术码 = {}
for l in open(os.path.join(根路, "歷經·术码对照.tsv"), encoding="utf-8"):
    c = l.rstrip("\n").split("\t")
    if len(c) >= 5 and c[0].strip().isdigit():
        for f in re.split("[·／/]", c[3]):
            if f.strip(): 术码[f.strip()] = (c[1], c[2])

表 = []
for f in sorted(术码):
    if f not in 全: continue
    链 = 及(f) - {f}
    用 = set()
    for g in 链 | {f}: 用 |= 用率.get(g, set())
    表.append((f, 术码[f][1], len(链), sorted(归根(用))))
表.sort(key=lambda x: (-x[2], -len(x[3]), x[0]))

# ── 三之二·數表之格（链之底：表只能由测得，不可由数推） ──
def _数格(名, src):
    m = re.search(r"pub const " + re.escape(名) + r"[^=]*=\s*\[", src)
    if not m: return 0
    i = m.end() - 1; d = 0; j = i
    while j < len(src):
        if src[j] == "[": d += 1
        elif src[j] == "]":
            d -= 1
            if d == 0: break
        j += 1
    return len(re.findall(r"(?<![\w.])-?\d+\.?\d*(?![\w.])", re.sub(r"//.*", "", src[i:j+1])))
表册, 格总 = [], 0
for _f in ("授时历rust/數表.rs", "授时历rust/授時歷.rs"):
    _s = open(os.path.join(根路, _f), encoding="utf-8").read()
    for _m in re.finditer(r"pub const ([^\s:]+)\s*:\s*\[([^;]+?);\s*(\d+)\s*\]", _s):
        _g = _数格(_m.group(1), _s)
        表册.append((_m.group(1), int(_m.group(3)), _g)); 格总 += _g
表册.sort(key=lambda x: -x[2])

# ── 四·出目 ──
o = []
add = o.append
add("//  ╔══《展之目 · 一条数要多少链》═══════════════════════════════════════════╗")
add("//  ║  把名一路拆回根，展到无可展 —— **令其深浅可见**                       ║")
add("//  ╚══════════════════════════════════════════════════════════════════════╝")
add("//")
add("//  〔此目何用〕码中之〔式〕係**元史之形**（极简）。元史之法，係**一术出一量、")
add("//    与之一名，下术直用其名** —— 九十三术即九十三个命名折叠点。")
add("//    **其形至简，而其後所压之链极深。**本目反其道而行：把名拆回根。")
add("//")
add("//  〔三等之据·免与元朝之认知错位〕每条展式皆书其据：")
add("//    **元史·名载** 关系已在其名（「半歲周」者歲周之半）· **元史·逼得** 不言其式而载其数")
add("//    · **本观所见** —— **元史直书其数而不言所自，此係本观之解**。")
add("//    —— **展示可以展到极限，而谁说的话必须分清。**")
add("//")
add(f"//  ══ 〇 · 根 —— 展无可展者 {len(set(率值) - 展名)} 个 ══════════════════════════")
根列 = sorted(set(率值) - 展名)
for k in range(0, len(根列), 6):
    add("//    " + " · ".join(f"{x}" for x in 根列[k:k + 6]))
add("//")
add(f"//  ══ 一 · 率之展 —— {len(展)} 条率，各自从哪几个根长出 ══════════════════")
add("//    〔器自验：以其根之数实算，与所载之率比〕" +
    ("✅ 全合" if not 坏 else f"❗ 不合 {len(坏)}")
    + (f"　〔码中无其率者 {len(无率)}：{'·'.join(无率)} —— 或码已径以其式算之，或码不用其量，非病〕" if 无率 else ""))
for 名, 式, 据, 由 in 展:
    星 = "**" if "本观" in 据 else ""
    add(f"//    {名:<10}＝ {式:<26}〔{星}{据}{星}〕")
    add(f"//      {由}")
for 名, 式, v, w in 坏:
    add(f"//    ❗ {名} 之展不合：载 {v} ／ 算 {w}")
add("//")
add(f"//  ══ 二 · 术之嵌 —— {len(表)} 术各嵌几术、落在哪几个根上 ══════════════════")
add("//    〔嵌〕其码所唤之术，递及其尽（去重）·〔根〕其链所涉诸率，一路展回根")
add("//    〔此二栏皆器自码求得，非人所填〕")
for f, 术, n, gs in 表:
    if n == 0 and len(gs) <= 2: continue
    add(f"//    {术:<24}〔{f}〕 嵌 {n:>2} 术 · 根 {len(gs):>2}")
    if n >= 8:
        add(f"//        根：{' · '.join(gs)}")
add("//")
add("//  ══ 三 · 链之底 —— **不只落在数上，还落在表上** ══════════════════════")
add("//    〔何以立此段〕展到无可展，其底有二：一曰**根数**（上文三十六），")
add("//      二曰**數表**。而表之每一格，**皆係实测之一数** ——")
add("//      **那才是「勘测变量」之所在。**")
add("//      表与数不同：数可由数推，**表只能由测得**。链走到表，就走到头了 ——")
add("//      **再往下不是算，是仪器、是夜、是人。**")
add(f"//    〔表 {len(表册)} 张 · 实数之格 {格总} 个〕")
for 名, 行数, 格 in 表册:
    if 格: add(f"//      {名:<12}{行数:>4} 行 · {格:>4} 数")
add("//")
add(f"//    ── **合：根 {len(根列)} 数 ＋ 表 {格总} 数 ＝ {len(根列)+格总} 个数** ──")
add("//       郭守敬写 元史:23741「推定朔弦望加時日月宿度」一句，其下压着十七术、十四根；")
add("//       而整部歷經，**站在这八百余个数上**。")
add("//       **一句轻描淡写之术文，是拿这些托举起来的。**")
add("//")
add("//  〔此目由 展目·生.py 所生，勿手改〕率之展在 歷經·率之展.tsv；")
add("//    嵌与根由器查 授時歷.rs 之源。改码之後重跑 `python3 展目·生.py --插rust` 即可。")
文 = "\n".join(o)

if "--插rust" in sys.argv:
    s = open(rs, encoding="utf-8").read()
    头 = "//  ╔══《展之目 · 一条数要多少链》"
    尾 = "//    嵌与根由器查 授時歷.rs 之源。改码之後重跑 `python3 展目·生.py --插rust` 即可。"
    if 头 in s:
        a = s.index(头); b = s.index(尾) + len(尾)
        s = s[:a] + 文 + s[b:]
    else:
        s = s.rstrip("\n") + "\n\n" + 文 + "\n"
    open(rs, "w", encoding="utf-8").write(s)
    print(f"  ✅ 已贴于卷末　率之展 {len(展)} 条（{'皆合' if not 坏 else f'不合 {len(坏)}'}）· 术 {len(表)}")
else:
    print(文)
