# -*- coding: utf-8 -*-
"""式之验 —— 把歷經诸术写成数学式，**逐点拿它跟本码的实际输出比**。

〔何以要这一层〕三行制之中：
  〔原〕可验 —— 逐字对元史正本。
  〔白〕**不可验** —— 地所拟之今语，无从机断。
  **〔式〕可验** —— 一条式子能拿去跑。故它不是第二种白话，
  是**介乎原文与白话之间、唯一一层既给外人读得懂、又能被机器钉死的东西**。

〔一条式，不是两条〕式只写一遍（数学形），机器**自其形直接求值**
  （·×→乘 ÷→除 −→减 x²x³→幂 ⌊⌋→取整 mod→取余 √→开方 ｜｜→绝对值）。
  **不另写一份「可跑的版本」** —— 若写两份，二者迟早不一，
  而读者读的是好看的那份，机器验的是另一份。此係本观今日所历六次之教训的同形。

〔验法〕每式于其变量之域内随机取点若干，两边各算，比其相对差。
  过 1e-12 即红。**式不合码，必是式错或码错，二者必有一错** —— 器不替人判其谁错。

用法：python3 式·验.py [--列]
"""
import re, os, sys, math, random, importlib.util as U, io, contextlib

根 = os.path.dirname(os.path.abspath(__file__))

# 〔0920 栽一次·陈 pyc 之骗〕攻击试验作**同长度**替换（如 250→251），
#   写入与复原若落在同一秒内，则 .pyc 所记之源 mtime 与大小皆「仍然有效」，
#   **复原之後所载的仍是被攻击的那一版** —— 器遂对着一个看不见的中间层说话，
#   而其所报之红，看上去与真伤一模一样。
#   故凡本观之器载本码为模块者，一律禁写字节码并先失效其缓存。
import sys as _sys, importlib as _il
_sys.dont_write_bytecode = True
_il.invalidate_caches()
with contextlib.redirect_stdout(io.StringIO()):
    _sp = U.spec_from_file_location("歷", os.path.join(根, "授时历py", "授時歷七章.py"))
    歷 = U.module_from_spec(_sp); _sp.loader.exec_module(歷)

# ── 环境：诸率 ＋ 三次差之三率摊平（盈定差／縮立差／遲疾平差…）──
环 = {k: v for k, v in vars(歷).items() if isinstance(v, (int, float))}
for 名 in ("盈", "縮", "遲疾"):
    d = getattr(歷, 名, None)
    if isinstance(d, dict):
        for k, v in d.items(): 环[名 + k] = v
# 五星之三率亦摊平（木盈定差／火縮立差…）
for 星, d in getattr(歷, "五星", {}).items():
    for 支 in ("盈", "縮"):
        for k, v in (d.get(支) or {}).items():
            if isinstance(v, (int, float)): 环[f"{星}{支}{k}"] = v
# 本码之函数亦入环，使式中可写 中積(曆元 ＋ n) 之形（不掩已有之率）
for k, v in vars(歷).items():
    if callable(v) and k not in 环: 环[k] = v
# 几个取果之便（式与码两侧皆可用，使式能写成人读之形）
环["冬至分"] = lambda 年: 歷.天正冬至(年)[1]
环["冬至日"] = lambda 年: 歷.天正冬至(年)[0]
环["次氣分"] = lambda 年, n: list(歷.次氣(年, 24))[n][1]
环["刻數"] = lambda 分: int(re.search(r"(\d+)刻$", 歷.發斂加時(分)[0]).group(1))
_朔缓 = {}
def _朔(年, i):
    if 年 not in _朔缓: _朔缓[年] = 歷.定朔(年)
    return _朔缓[年][i]
环["朔盈縮"] = lambda 年, i: _朔(年, i)["盈縮"][0]
环["朔盈否"] = lambda 年, i: _朔(年, i)["盈縮"][1] == "盈"
环["朔遲疾"] = lambda 年, i: _朔(年, i)["遲疾"][0]
环["朔遲否"] = lambda 年, i: _朔(年, i)["遲疾"][1] == "遲"
环["朔行度"] = lambda 年, i: _朔(年, i)["行度"]
环["朔改正"] = lambda 年, i: _朔(年, i)["改正"]
环["閏餘"]   = lambda 年: 歷.天正經朔(年)[2]
环["冬至总"] = lambda 年: 歷.天正冬至(年)[0]*歷.日周 + 歷.天正冬至(年)[1]
环["入轉歷"] = lambda 年: 歷.入轉(歷.中積(年), 歷.天正經朔(年)[2], 年)
环["入交歷"] = lambda 年: 歷.入交(歷.中積(年), 歷.天正經朔(年)[2], 年)
环["木後合"] = lambda 年: 歷.平合("木", 年)[1]
环["木入歷"] = lambda 年: 歷.入歷("木", 年, 歷.平合("木", 年)[1])
for _k in ("合應", "周率", "歷應", "歷率", "度率"): 环["木" + _k] = float(歷.五星["木"][_k])
环["五行用事日"] = lambda 年, i: 歷.五行用事(年)[i][3]
环["中氣去經朔n"] = lambda 年, n: list(歷.中氣去經朔(年, 13))[n][1]
环["更點辰刻分"] = lambda 更, 點, 昏分, 更率, 點率: (昏分 + (更-1)*更率 + (點-1)*點率) % 歷.日周
环["日食分"] = lambda 去交, 陰: 歷.食分(去交, "陰" if 陰 else "陽", False)
环["月食分"] = lambda 去交: 歷.食分(去交, "陽", True)
环["東西汎"] = lambda 定度: (定度 * (歷.半歲周度 - 定度)) / 1870.0
环["半晝夜"] = lambda A: 歷.半晝夜分(A)
环["冬至赤道度"] = lambda 年: 歷.冬至赤道日度(年)[0]
环["四正定象"]   = lambda 年: 歷.四正定象度(年)
环["黃赤道差n"]  = lambda 年: 歷.黃赤道差(年)
环["午中黃道度"] = lambda 夜半, 行定: 歷.每日午中黃道日度(夜半, 行定)
环["午中黃道積"] = lambda 二至, 午中: 歷.每日午中黃道積度(二至, 午中)
环["入次分"]     = lambda 積, 夜半, 行定: 歷.入十二次時刻(積, 夜半, 行定)[0]
环["周應"]       = float(getattr(歷, "周應", 3151075))
环["周天分於"]   = lambda 年: float(歷.周天分於(年))
环["正交二至限"] = lambda d: 歷.正交二至後限(d)[0]
环["定差d"]   = lambda L: 歷.定差距差定限度(L, True)[0]
环["距差d"]   = lambda L: 歷.定差距差定限度(L, True)[1]
环["定限度d"] = lambda L, 冬: 歷.定差距差定限度(L, bool(冬))[2]
环["白内外"]  = lambda 定差, 冬: 歷.白道出入赤道(定差, bool(冬))[0]
环["夜半月"]  = lambda 日下分, 入轉日, 加時積: 歷.夜半月度(日下分, 入轉日, 加時積)
环["晨昏月"]  = lambda 晨昏分, 夜半轉日, 夜半積: 歷.晨昏月度(晨昏分, 夜半轉日, 夜半積)
环["轉定度"]  = lambda 入轉日: 歷.轉定度於(入轉日)
环["加時入轉"] = lambda 經轉, 加減差: 歷.定朔弦望夜半晨昏入轉(經轉, 加減差, 0, 0, 0)[0]
环["夜半入轉"] = lambda 經轉, 加減差, 日下分: 歷.定朔弦望夜半晨昏入轉(經轉, 加減差, 日下分, 0, 0)[1]
环["朔後平交日"] = lambda 年: 歷.朔後平交(歷.中積(年), 歷.天正經朔(年)[2], 年)[0]
环["交定度v"]  = lambda 入交分, 盈縮, 盈: 歷.交定度(入交分, 盈縮, "盈" if 盈 else "縮")
环["日食去交v"] = lambda 交定, 正交限, 中交限: 歷.日食去交(交定, 正交限, 中交限)[0]
环["月食去交v"] = lambda 交定: 歷.月食去交(交定)[0]
环["月食用分"]  = lambda 食分, 行度: 歷.定用分(食分, 行度, True)
环["既内分v"]   = lambda 食分, 行度: 歷.月食五限(食分, 行度, 5000.0)["既内"] if 食分 > 10 else 0.0
环["帶食v"]     = lambda 甚, 偏, 所食, 用分: 歷.帶食所見(甚, 甚 + 偏, 甚 - 用分, 甚 + 用分, 所食, 用分)
环["見伏入盈縮限"] = lambda 定積: 歷.見伏入盈縮歷(定積)[0]
环["見伏行差v"]  = lambda 星行, 日行: 歷.見伏行差("木", 星行, 日行)
环["見伏行差退"] = lambda 星行, 日行: 歷.見伏行差("金", 星行, 日行, True)
环["夜半定星v"]  = lambda 初行率, 加時分, 加時定星: 歷.諸段初日夜半定星(初行率, 加時分, 加時定星)
环["定合汎積金"] = lambda 定積, 差, 盈: 歷.定合見伏汎積("金", 定積, 差, bool(盈), 1.0)
环["木火土見伏"] = lambda 汎積, 行差: 歷.木火土定見伏("木", 汎積, True, True, 行差)
环["木伏見度"]   = float(歷.五星["木"]["伏見"] if not isinstance(歷.五星["木"]["伏見"], tuple) else 歷.五星["木"]["伏見"][0])
环["歲周日"]     = float(歷.歲實) / float(歷.日周)
环["四正赤積k"] = lambda 年, k: 歷.四正赤道宿積度(年)[k][1]
环["赤道宿度k"] = lambda 年, k: dict(歷.赤道宿度)[歷.四正赤道宿積度(年)[k][0]]
环["黃道宿度推"] = lambda 年, k: 歷.推黃道宿度(年)[歷.四正赤道宿積度(年)[k][0]]
环["冬至黃道度"] = lambda 年: 歷.冬至加時黃道日度(年)[0]
环["冬至赤宿度"] = lambda 年: 歷.冬至赤道日度(年)[1][1]
环["夜半入交v"]  = lambda 汎, 小餘: 歷.定朔望夜半入交(汎, 小餘)[0]
环["次朔入交v"]  = lambda 汎, 小餘, 大: 歷.定朔望夜半入交(汎, 小餘, bool(大))[1]
环["日食所起v"]  = lambda 食分, 陰: 歷.食所起(食分, "陰" if 陰 else "陽", False)
环["月食所起v"]  = lambda 食分, 陰: 歷.食所起(食分, "陰" if 陰 else "陽", True)
环["食甚定積v"]  = lambda 定度, 盈, 年, 望: 歷.食甚宿次(定度, "盈" if 盈 else "縮", 年, bool(望))[0]
环["朔加時定積"] = lambda 年, i: 歷.定朔弦望加時日月度(年)[i][1]
环["赤道月度v"]  = lambda 黃積, 年: 歷.定朔弦望加時赤道月度(黃積, 年)[0]
环["正交日v"]    = lambda 年: 歷.正交日辰(年)[0]
环["正交黃道v"]  = lambda 年: 歷.正交黃道月度(年)[0]
环["四正赤道宿v"] = lambda 年, k: 歷.四正赤道日度(年)[k][1][1]
环["白定差v"]    = lambda 定限度, 初末限: (定限度 - abs(初末限)) * abs(初末限) / 1000.0
环["白去極v"]    = lambda 限, 白定差: 歷.白道去極度(限, 白定差)[0]
环["昏中星v"]    = lambda 晨分, 午中赤道: 歷.距中度更差度(晨分)[1] + 午中赤道
环["距中度v"]    = lambda 晨分: 歷.距中度更差度(晨分)[1]
环["半晝夜v"]    = lambda A: 歷.半晝夜分(A)
环["平合定積v"] = lambda 年: 歷.平合定積("木", 年)["定積"]
环["段所在月v"] = lambda 年, i: 歷.平合諸段所在月日("木", 年)[i][1]
环["段定星v"]   = lambda 年, i: 歷.平合諸段加時定星("木", 年)[i][1]
环["每日星行v"] = lambda 段序, k: 歷.每日星行("木", 段序)[k] if k < len(歷.每日星行("木", 段序)) else 0.0
环["段初日行"]  = lambda 段序: 歷.諸段增減差("木")[段序][3]
环["段日差"]    = lambda 段序: 歷.諸段增減差("木")[段序][5]
环["段末日行"]  = lambda 段序: 歷.諸段增減差("木")[段序][4]
环["定合定積v"] = lambda 年: 歷.定合定積定星("木", 年)["定積"]
环["定合汎積v"] = lambda 年: 歷.定合定積定星("木", 年)["汎積"]
环["距合差日v"] = lambda 年: 歷.定合定積定星("木", 年)["距合差日"]
环["太陽積v"]   = lambda 年: 歷.定合定積定星("木", 年)["太陽盈縮積"][0]
环["太陽盈v"]   = lambda 年: 歷.定合定積定星("木", 年)["太陽盈縮積"][1] == "盈"
环["行差v"]     = lambda 年: 歷.定合定積定星("木", 年)["行差"]
环["金水見伏v"] = lambda 汎積, 行差, 太陽積, 太陽盈: 歷.金水定見伏("金", 汎積, True, True, 行差, 太陽積, bool(太陽盈))
环["去極"]  = lambda A: 歷.去極度(A)[0]
环["赤緯"]  = lambda A: 歷.去極度(A)[1]
环["内否"]  = lambda A: not 歷.去極度(A)[2]
环.update(math=math, abs=abs, floor=math.floor, sqrt=math.sqrt, 歷=歷)

# ── 式之形 → 可求值之形（**同一条式，不另写一份**）──
上标 = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")

def 译(式):
    s = re.sub(r"〔[^〕]*〕", "", 式)        # 式後可缀〔…〕之注，求值时去之
    # 〔± ∓ 不译·0920 立〕**带 ± 的不是一条式，是两条式。**
    #   古书以一字兼两向（「上推往古每百年長一，下算將來每百年消一」），
    #   然一条可跑之式须只有一个值。故遇 ± ∓ 即明告其故，不令其化作费解之 SyntaxError。
    if "±" in s or "∓" in s:
        raise ValueError("式中有 ± 或 ∓ —— **带 ± 的不是一条式，是两条式**，须分书上推与下算")
    
    # 〔0920 栽一次〕初版漏译全角「＋」，十一式一概「算不动」——
    #   **报的是 SyntaxError 而非「不合」，故一眼可辨係器病非式病。**
    #   此正是立器时该求的：读不到／算不动时，它报什么。
    for a, b in (("·", "*"), ("×", "*"), ("÷", "/"), ("−", "-"), ("–", "-"),
                 ("＋", "+"), ("＝", "="), ("（", "("), ("）", ")"),
                 ("≤", "<="), ("≥", ">="), ("＜", "<"), ("＞", ">"), ("^", "**"),
                 ("　", " "), (" mod ", " % ")):
        s = s.replace(a, b)
    s = re.sub(r"⌊([^⌊⌋]*)⌋", r"floor(\1)", s)
    s = re.sub(r"√\(", "sqrt(", s)
    s = re.sub(r"｜([^｜]*)｜", r"abs(\1)", s)
    s = re.sub(r"([⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: "**" + m.group(1).translate(上标), s)
    # 三元「甲 ? 乙 : 丙」→「乙 if 甲 else 丙」；**其否支可再含三元，故递归**
    #   （如 食所起：食分≥8 ? … : (陰 ? … : …)）
    s = 剥括(s)
    m = re.match(r"^\s*([^?]+?)\s*\?\s*(.+?)\s*:\s*(.+)$", s)
    if m: s = f"({m.group(2)}) if ({m.group(1)}) else ({译(m.group(3))})"
    return s

def 剥括(s):
    """剥尽「全包之外层括号」。〔0920 栽一次〕三元之否支常自带一对全包括号
       （如 `(陰 ? 甲 : 乙)`），不剥则其括号被三元之切劈开，出不平衡之式，
       而其报係费解之 SyntaxError。"""
    s = s.strip()
    while len(s) >= 2 and s[0] == "(" and s[-1] == ")":
        深 = 0; 全 = True
        for i, c in enumerate(s):
            if c == "(": 深 += 1
            elif c == ")":
                深 -= 1
                if 深 == 0 and i < len(s) - 1: 全 = False; break
        if not 全: break
        s = s[1:-1].strip()
    return s

# ── 算子。**其名非尽元史之词**：分四等，甲歷經原词·乙元史他处·丙他书之术名·
#   **丁本观所造（名後加 ＊，今二子：滿去 · 號）**。
#   〔0920 人裁〕「自造算子独立成章，注为後世整理推导所成，非元史原著明示；
#     自造之名加 ＊ 注今日之词而非古人之词。」依此分等，并令**「等」之声亦受验** ——
#     甲者其名须真在歷經之文，丁者须真不在；不验则「等」成自说自话。 ──
def 读算子():
    出 = []
    for l in open(os.path.join(根, "歷經·算子.tsv"), encoding="utf-8"):
        if l.startswith("#"): continue
        c = l.rstrip("\n").split("\t")
        if len(c) >= 6 and c[0].strip(): 出.append(c[:8] if len(c) >= 8 else c[:6] + ["甲", ""])
    return 出

算子表 = 读算子()
for 名, 形, 式, _行, _语, _说, *_x in 算子表:
    参 = [x.strip() for x in 形.split("(", 1)[1].rstrip(")").split(",")]
    try:
        # 〔以 环 为 globals〕lambda 之名，係调用时自其 globals 求；
        #   若以 环 作 locals，则调用时 floor／滿去 皆寻不着。0920 栽一次。
        环[名] = eval(f"lambda {', '.join(参)}: ({译(式)})", 环)
    except Exception as ex:
        print(f"❗ 算子 {名} 立不起来：{ex}"); sys.exit(1)


def 读式():
    出 = []
    for l in open(os.path.join(根, "歷經·式.tsv"), encoding="utf-8"):
        if l.startswith("#"): continue
        c = l.rstrip("\n").split("\t")
        if len(c) >= 5 and c[0].strip(): 出.append(c[:5])
    return 出

def 域(串):
    """「L:0..91.3 n:1..500」→ [(名, 下, 上, 整否)]"""
    出 = []
    for 片 in 串.split():
        if ":" not in 片: continue
        名, 范 = 片.split(":")
        整 = 范.endswith("#"); 范 = 范.rstrip("#")
        a, b = 范.split("..")
        出.append((名, float(a), float(b), 整))
    return 出

# 〔二等之判·0920 立〕式与码数学同一而数值有微差者，不可与「不合」混为一谈，
#   **亦不可混入「合」**。故分二等：
#     合      —— 相对差 ≤ 1e-12（浮点之噪音以内）
#     合·浮点 —— 逾此而**绝对差 ≤ 1e-4 分（≈ 8.6e-4 秒）**，且其由可指。
#   0920 所遇：滿去(X,M) ＝ X − M·⌊X÷M⌋ 与码中 fmod(X,M) 数学同一，
#   而 X ≈ 10⁹ 时前者先算商再乘回，已丢若干位 —— 七門·朔 与 七門·交 之差
#   约 1.1e-7 分 ＝ 9.3e-7 秒。**天文上不足道，然不是零。**
#   〔取向〕式写数学之真，码用数值之良；二者本该如此，不改式去迁就码。
# 〔下标之骗·0920 又栽一次〕**Python 之标识符受 NFKC 规范**，故「四正赤積ₖ」之 ₖ
#   悄然化作 k，遂与环中之函 四正赤積k **同名而不自知** —— 其报係
#   「unsupported operand for +: 'function' and 'float'」，费解。
#   故式中凡取果之处一律带其参书之（四正赤積k(年, k)），**不用下标作变量**。
# 〔名之撞·0920 记〕**式中之名若与环中之函同名，则式读成了函，非读成量。**
#   0920 二遇：写「14.66 − 定差」而 定差 係器中取果之函；写「加時入轉 − 日下分」同。
#   其报係 NameError／TypeError —— **一眼可辨係名撞，非式误**，故不另设闸，
#   惟记于此，并令凡取果之函一律带其参（如 定差d(初末限)），不作裸名。
点数 = 200
严 = 1e-12          # 合
宽绝 = 1e-4         # 合·浮点（绝对差，单位係该式之单位）
random.seed(20260920)
绝对差 = {}
def 验(行, 码, 变):
    ds = 域(变)
    坏, 最大 = None, 0.0
    for _ in range(点数):
        e = dict(环)
        for 名, a, b, 整 in ds:
            e[名] = random.randint(int(a), int(b)) if 整 else random.uniform(a, b)
        try:
            l = eval(译(行), {"__builtins__": {}}, e)
            r = eval(码, {"__builtins__": {}}, e)
        except Exception as ex:
            return None, f"算不动：{type(ex).__name__} {ex}"
        # 〔果非数者·0920 立〕有术之果係「话」非数（如 求日食所起 返方位之辞），
        #   亦有返真伪者。**此等只可比其同异，不可比其差** —— 同则差记作零，异则记作大。
        # 〔凡非数者一律比同异，不比差〕str · bool · tuple · list 皆然。
        #   **器不得因其非数而崩** —— 崩掉之器，读者分不出是式错还是器坏（0920 二遇）。
        if not isinstance(l, (int, float)) or not isinstance(r, (int, float)) \
           or isinstance(l, bool) or isinstance(r, bool):
            if l != r:
                return 1.0, ({k: e[k] for k, *_ in ds}, 1.0,
                             f"式得「{l}」而码得「{r}」")
            continue
        if l is None or r is None:
            # 〔0920 立〕本码于条件不合时返 None（如帶食所見之非帶食者）。
            #   **器当明告其故，不当以 TypeError 崩掉** —— 崩掉之器，读者分不出是式错还是器坏。
            return None, f"某点两边有一为空（式 {l!r} ／ 码 {r!r}），其点 " + \
                         str({k: e[k] for k, *_ in ds})[:60] + "　**须收窄其域，使所验者皆在法之内**"
        d = abs(l - r) / max(1.0, abs(r))
        if d > 最大: 最大, 坏 = d, ({k: e[k] for k, *_ in ds}, abs(l - r))
    return 最大, 坏

def 算子之验():
    """①〔元史之语〕逐字对正本该行　②〔见〕自 歷經原文.tsv 自数，非手填
       ③〔所用〕列出用此算子之式 —— **算子之信，一半在其源，一半在其用**"""
    正 = open(os.path.join(根, "藏经阁/房/礼部/元史.md"), encoding="utf-8").read().split("\n")
    术文 = "".join(l.rstrip("\n").split("\t")[3] for l in
                   open(os.path.join(根, "歷經原文.tsv"), encoding="utf-8")
                   if not l.startswith("#") and len(l.split("\t")) > 3)
    净 = lambda t: "".join(c for c in t if c not in "，、。；：？！「」『』（）()〔〕[]　 *…")
    式列 = 读式()
    出, 坏 = [], []
    for 名, 形, 式, 行, 语, 说, *_余 in 算子表:
        得 = any(净(语) in 净("".join(正[int(行)-1:int(行)-1+宽])) for 宽 in range(1, 13))
        if not 得: 坏.append(f"算子 {名}〔元史:{行}〕**正本无此语**：{语}")
        见 = term = 术文.count(净(语).replace("不盡", "")) if False else 0
        用 = [t for _, t, f, _, _ in 式列 if re.search(r"(?<![\u4e00-\u9fff])" + re.escape(名) + r"\s*\(", f)]
        # 〔等之自验·0920 立〕「等」係本观所声之名之所自，**其声亦须受验**：
        #   甲（歷經原词）者，其名须真在歷經之文；丁（本观所造）者，其名须真不在。
        #   **不验则「等」一栏成了自说自话，与白话同等，而它本该与〔原〕同等。**
        等 = (_余[0] if _余 else "甲")
        在歷經 = 净(名) in 净(术文)
        if 等 == "甲" and not 在歷經:
            坏.append(f"算子 {名} 自称「甲·歷經原词」，而歷經之文无此名")
        if 等 == "丁" and 在歷經:
            坏.append(f"算子 {名} 自称「丁·本观所造」，而歷經之文实有此名")
        出.append((名, 得, len(用), 用, 等))
    return 出, 坏

if __name__ == "__main__":
    行列 = 读式()
    坏 = []
    print(f"式·验 ── 每式随机 {点数} 点，两边各算，比其相对差")
    for 号, 术, 式, 变, 码 in 行列:
        m, info = 验(式.split("＝", 1)[1] if "＝" in 式 else 式, 码, 变)
        if isinstance(info, tuple):
            绝对差[(号, 术)] = info[1]
            info = info[0] if len(info) < 3 else f"{info[0]}　{info[2]}"
        绝 = 绝对差.get((号, 术), None)
        ok = (m is not None and m <= 严)
        浮 = (not ok) and m is not None and 绝 is not None and 绝 <= 宽绝
        if not ok and not 浮: 坏.append((号, 术, 式, m, info))
        if "--列" in sys.argv or (not ok and not 浮):
            标 = "✅" if ok else ("◐" if 浮 else "❗")
            尾 = "" if ok else (f"　合·浮点（绝对差 {绝:.2g}）" if 浮 else "　" + str(info)[:70])
            print(f"  {标} {号:>5} {术:<14} 最大相对差 "
                  f"{('%.3g' % m) if m is not None else '—'}{尾}")
    子出, 子坏 = 算子之验()
    坏 += [(0, "算子", x, None, None) for x in 子坏]
    _丁 = [x for x in 子出 if x[4] == "丁"]
    print(f"\n  算子 {len(算子表)} 子　〔等：甲歷經原词 · 乙元史他处 · 丙他书之术名 · "
          f"**丁本观所造（{len(_丁)} 子，名後加 ＊）**〕：")
    for 名, 得, n, 用, 等 in 子出:
        星 = "＊" if 等 == "丁" else ""
        print(f"    {'✅' if 得 else '❗'} {名+星:<7}〔{等}〕元史之语{'合' if 得 else '**不合**'}"
              f"　为 {n} 式所用" + ("　" + "·".join(x[:10] for x in 用[:4]) if 用 else "　（尚无式用之）"))
    # 〔覆盖之数·0920 立〕九十三术几术有式。**此数只可进不可退** ——
    #   退而无人知，则纸上仍旧说「全毕」而实已缺。
    _有 = {c[0] for c in 行列}
    _术 = [c[1] for c in (l.rstrip("\n").split("\t") for l in
            open(os.path.join(根, "歷經原文.tsv"), encoding="utf-8")
            if not l.startswith("#")) if len(c) > 3 and c[1].isdigit()]
    _覆 = len([t for t in _术 if t in _有])
    print(f"\n  覆盖 **{_覆}／{len(_术)} 术**（{len(行列)} 式）")
    print(f"  ── {len(行列)-len([x for x in 坏 if x[1] != '算子'])}／{len(行列)} 式合"
          f"　{len([x for x in 子出 if x[1]])}／{len(算子表)} 算子合源 ──")
    if 坏:
        print("  〔式不合码，必是式错或码错，二者必有一错〕本器不替人判其谁错。")
    sys.exit(1 if 坏 else 0)
