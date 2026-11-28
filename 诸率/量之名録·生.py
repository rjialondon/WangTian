# -*- coding: utf-8 -*-
"""量之名録 —— 某量係某术所產，某术受某量。

〔何以立此録·0921〕0920 人问「依赖关系很松散哟」，一查乃知：
  **此前所量者是「唤」，不是「倚」。** 元史之术多作「**置**某某，以某某乘之」——
  那個「某某」係上一术算好、**由唤者遞入**者；此等依倚走**参数**不走调用，
  唤之图照不出。89 术函之中，自足者只 27，受料者 62。
  欲得真图，须先立此録：**某量係某术所產**。

〔何以为据·不臆〕不以人意指派，而**自实际调用点学之**：
  凡 `let x = g(…)` 者，谓 x 係 g 所產；
  凡 `f(…, x, …)` 者，谓 f 之该位之参受 x —— 由是得「某量係某术所產」之边。
  **证据係本观四版之码，非元史明文** —— 故此録係「本码之依倚」，
  可作读元史之助，而**不得反过来当作元史之义**。

〔所出〕量之名録.md：每量一行 —— 量名 · 所產之术（及其证数）· 所入之术 · 深。
  无所產者别立一节「**外来之量**」：或係年·勘之类之初值，或係表中所取，
  或係本码未及之处 —— **各留其名，不假充**。

用法：python3 量之名録·生.py > 量之名録.md
"""
import os, re, sys, collections
根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
名re = r"[一-鿿A-Za-z_][一-鿿\w]*"
# 不入本録之參：沿用既有年、勘與序數／筆數的排除口徑。
# 〔1027〕Rust 的 k／n 已按各函含義改名；排除口徑須隨名走，不能把勘校誤認成他術之產。
给 = {"年", "k", "勘", "n", "星", "勘校", "朔數", "末行序", "干支序", "氣數", "中氣數"}
# 此兩參原名 A／L，此前未收入名録。改中文不等於已核實跨語言參位與賦值來源：
# 本器仍有跨版參序不一、同函後次綁定覆蓋前次來源的限制，故本輪維持原收錄邊界。
# 待核者可能由他術算出，不能列作「给」，也不能將目前掃出的來源當成實證。
待核参 = {"赤道積度值", "黃道積度值"}

def 读(p):
    q = os.path.join(根, p)
    return open(q, encoding="utf-8").read() if os.path.exists(q) else ""

def 参(t, k):
    d = 0; a = None
    for i in range(k, len(t)):
        if t[i] == "(":
            d += 1
            if d == 1: a = i + 1
        elif t[i] == ")":
            d -= 1
            if d == 0: return t[a:i]
    return ""

def 切(t):
    o = []; d = 0; c = ""
    for ch in t:
        if ch in "(<[": d += 1
        elif ch in ")>]": d -= 1
        if ch == "," and d == 0: o.append(c); c = ""
        else: c += ch
    if c.strip(): o.append(c)
    return [x.strip() for x in o if x.strip()]

# ── 一·取 rust 诸函之签名（参名即量名）──
# 〔0921 正一误〕签名跨行者（`pub fn f(a: X,` … `) -> T {`），其间若夹注行，
#   参数解析连注一并吞入，遂生出名叫「//〔式〕求定朔加時入轉：…〔域〕經朔入轉」之「量」。
#   〔式〕入码之後此病始现，四条garbage之量混入名録且其序不定（注内之字随插入序而变）。
#   故取签之前先去整行之注。**与唤之图、调用点同病之第三处 —— 器扫码，勿扫注。**
源 = "\n".join(x for x in 读("授时历rust/授時歷.rs").split("\n")
                if not re.match(r"\s*//", x))
签 = {}
for m in re.finditer(r"^pub fn (" + 名re + r")\s*\(", 源, re.M):
    签[m.group(1)] = [p.split(":")[0].strip() for p in 切(参(源, m.end() - 1))]

# ── 二·术之名（自 歷經·术码对照.tsv）──
术函 = set()
for l in open(os.path.join(根, "歷經", "歷經·术码对照.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    f = l.rstrip("\n").split("\t")
    if len(f) > 3 and f[3].strip():
        for x in f[3].split("／"): 术函.add(x.split("〔")[0].strip())
    elif len(f) > 4 and f[4].strip(): 术函.add(f[4].split("〔")[0].strip())
术函 &= set(签)

# ── 三·自调用点学「某量係某函所產」──
def 体们(t):
    L = t.split("\n"); 出 = []; i = 0
    while i < len(L):
        m = (re.match(r"^(?:pub )?fn (" + 名re + r")\s*[(<]", L[i]) or
             re.match(r"^def (" + 名re + r")\s*\(", L[i]) or
             re.match(r"^(?:inline |static )?[一-鿿\w:<>,&\* ]*?(" + 名re + r")\s*\([^;]*$", L[i]))
        if m:
            d, j, 开 = 0, i, False
            while j < len(L):
                x = re.sub(r"//.*", "", L[j]); d += x.count("{") - x.count("}")
                if "{" in x: 开 = True
                if 开 and d <= 0: break
                j += 1
            出.append((m.group(1), "\n".join(L[i:j + 1]))); i = j + 1
        else: i += 1
    return 出

產 = collections.defaultdict(collections.Counter)   # 量 → {所產之函: 证数}
受 = collections.defaultdict(set)                    # 量 → {所入之函}
# 〔四版皆扫〕四版之唤法不同，其调用点各异 —— 并而学之，证据乃厚。
_源目 = [("授时历rust", ".rs"), ("授时历py", ".py"),
         ("授时历cpp", (".hpp", ".cpp")), ("授时历c", (".c", ".h"))]
_件 = [(d, f) for d, ext in _源目 for f in os.listdir(os.path.join(根, d)) if f.endswith(ext)]
for _d, f in _件:
    t = 读(f"{_d}/{f}")
    # 〔只逐函体扫，不扫全文〕0921 实证：若并以全文为一体扫之，
    #   变量绑定跨函泄漏，遂生「某量係定朔所產」之类假边（其证数皆一）。
    for _, 体 in 体们(t):
        # 〔0921 正一误〕调用点须自**码**求，不可自注求。〔式〕注满是「术名(…)」之形
        #   （`約(滿去(中積(年) ＋ 氣應, 旬周), 日周)`），式插入之後尽数中此正则，
        #   所学之「量←术」遂掺假边。故先去整行之注（本观之注皆整行，不作行尾注）。
        体 = "\n".join(x for x in 体.split("\n")
                       if not re.match(r"\s*(//|#)", x))
        绑 = {}
        for m in re.finditer(r"(?:let\s+(?:mut\s+)?)?\(?([^=;{}\n]{1,150}?)\)?\s*=\s*(" + 名re + r")\s*\(", 体):
            左, g = m.group(1), m.group(2)
            if g in 签:
                for v in re.findall(名re, 左):
                    if v != "mut": 绑[v] = g
        for m in re.finditer(r"(?<![一-鿿\w])(" + 名re + r")\s*\(", 体):
            h = m.group(1)
            if h not in 签: continue
            实 = 切(参(体, m.end() - 1))
            for i, x in enumerate(实):
                if i >= len(签[h]): break
                量 = 签[h][i]
                if 量 in 给 or 量 in 待核参: continue
                受[量].add(h)
                for v in re.findall(名re, x):
                    if v in 绑 and 绑[v] != h: 產[量][绑[v]] += 1

# ── 四·出 ──
# 本器以二字以上中文參名作收錄門檻；字母名也可能承載真量，改名本身不構成來源證據。
是量 = lambda x: len(re.findall(r"[一-鿿]", x)) >= 2
# 〔标非量〕凡判定之标（bool）非「量」，乃「态」—— 别为一类，不入名録之主表。
标 = {"月食", "大月", "退合", "盈否", "陰", "望", "晨", "見", "退", "冬至後",
      "正交後", "水夕伏晨見", "疾否", "盈縮", "在初", "初"}
量 = sorted({p for h in 签 for p in 签[h] if p not in 给 and p not in 待核参 and 是量(p) and p not in 标})
标用 = sorted({p for h in 签 for p in 签[h] if p in 标})
有產 = [q for q in 量 if 產[q]]
# 〔由名推·别为一等〕量名与术名相合者（一含其一），推其所產 ——
#   **此係由名而推，非由用而得**，故别立一等，不与「由用推」相混。
名推 = {}
for q in 量:
    if 產[q]: continue
    c = sorted((h for h in 术函 if (h in q or q in h) and len(h) >= 2),
               key=lambda h: -len(h))
    if c: 名推[q] = c[:3]
无產 = [q for q in 量 if not 產[q] and q not in 名推]
print("# 量之名録 —— 某量係某术所產\n")
print("> **此録係器所生**（`量之名録·生.py`），自本观四版之码之**实际调用点**学得，")
print("> **非元史明文** —— 可作读元史之助，而不得反过来当作元史之义。\n")
print(f"> 量凡 **{len(量)}** 种：由用推得所產者 **{len(有產)}** · "
      f"由名推者 **{len(名推)}** · 外来者 **{len(无產)}**。\n")
print("## 有所產之量\n")
print("| 量 | 所產之术〔证数〕 | 所入之术 |")
print("|---|---|---|")
for q in 有產:
    # 〔0921 正一误·平票无定序〕`most_common()` 之平票依插入序，而插入序自
    #   集合之迭代来 —— 随 hash 种子而变，**同一份码两跑两録**。今以（−数, 名）定序。
    p = "·".join(f"{g}〔{c}〕" for g, c in
                 sorted(產[q].items(), key=lambda kv: (-kv[1], kv[0])))
    r = "·".join(sorted(受[q])[:6]) + ("…" if len(受[q]) > 6 else "")
    print(f"| `{q}` | {p} | {r} |")
print(f"\n## 由名推之量〔**非由用而得，係由名而推** —— {len(名推)} 种〕\n")
print("> 量名与术名相合者（一含其一），推其所產。**此等只可作候，不作据。**\n")
print("| 量 | 所疑之术〔由名推〕 | 所入之术 |")
print("|---|---|---|")
for q in sorted(名推):
    r = "·".join(sorted(受[q])[:6]) + ("…" if len(受[q]) > 6 else "")
    print(f"| `{q}` | {'·'.join(名推[q])} | {r} |")
print(f"\n## 态之标〔**非量，乃判定之标**（bool）—— {len(标用)} 种〕\n")
print("> 盈否·陰·月食·大月·退合…之类，係**态**而非**量** —— 其值非某术所產，")
print("> 乃某术**并出**之判（如 盈縮差 兼返「盈」「縮」之名）。故别为一类，不入主表。\n")
print("> " + " · ".join(f"`{x}`" for x in 标用) + "\n")
print("\n## 外来之量〔无所產·各留其名，不假充〕\n")
print("> 或係唤者所给之初值 · 或自數表中取 · 或本码未接之处。**器不判，只列。**\n")
print("| 量 | 所入之术 |")
print("|---|---|")
for q in 无產:
    r = "·".join(sorted(受[q])[:8]) + ("…" if len(受[q]) > 8 else "")
    print(f"| `{q}` | {r} |")
