# 授時歷今修 · 外证：原文与今修并排，对天之实
# 用法：python3 外证.py [--数据 目录]
#   数据不随仓：首跑自取于下列之址，存于 --数据 所指之目录（默认系统临时目录下「授时历今修·外证数据」）。
#   NASA 月相表  https://eclipse.gsfc.nasa.gov/phase/phasesNNNN.html
#   NASA 月食表  https://eclipse.gsfc.nasa.gov/LEcat5/LENNNN-NNNN.html（亦取其所附之 ΔT）
#   SIMBAD       https://simbad.cds.unistra.fr/simbad/sim-script（箕宿距星 γ Sgr 于各年代之 FK5 平位；不通则换 simbad.cfa.harvard.edu）
#   冬至真时：以日行公式（Meeus 低精度式）求太阳视黄经 270° 之力学时，减 NASA 所附 ΔT。
import os, re, sys, math, tempfile, urllib.request, urllib.parse, importlib.util as u, io, contextlib

根 = os.path.dirname(os.path.abspath(__file__))
据 = sys.argv[sys.argv.index("--数据") + 1] if "--数据" in sys.argv else os.path.join(tempfile.gettempdir(), "授时历今修·外证数据")
os.makedirs(据, exist_ok=True)

def 取(名, 址, 数据=None):
    p = os.path.join(据, 名)
    if not os.path.exists(p):
        for 次 in range(3):                              # 网时有断，重试三次
            try:
                b = urllib.request.urlopen(urllib.request.Request(址, data=数据), timeout=120).read(); break
            except OSError:
                if 次 == 2: raise
        open(p, "wb").write(b)
    return open(p, encoding="latin-1" if 名.endswith(".html") else "utf-8").read()

月相 = {k: 取(f"phases{k}.html", f"https://eclipse.gsfc.nasa.gov/phase/phases{k}.html") for k in ("1201", "1301", "2001")}
月食 = {k: 取(f"LE{k}.html", f"https://eclipse.gsfc.nasa.gov/LEcat5/LE{k}.html")
        for k in ("0001-0100", "0101-0200", "0201-0300", "1201-1300", "1301-1400", "1601-1700", "1801-1900", "2001-2100")}
年代 = {1280: "1280.96", 1600: "1599.97", 2000: "1999.97", 2025: "2024.97"}
脚本 = "output console=off script=off\n" + "".join(f'format object "{y}|%COO(d;A D;FK5;J{e};{e})"\nquery id gam Sgr\n' for y, e in 年代.items())
星文 = None
for 站 in ("https://simbad.cds.unistra.fr", "https://simbad.cfa.harvard.edu"):      # 主站不通则换哈佛镜像
    try:
        星文 = 取("simbad_gamSgr.txt", 站 + "/simbad/sim-script", urllib.parse.urlencode({"script": 脚本}).encode()); break
    except OSError as 误:
        print(f"〔SIMBAD 不通〕{站}：{误}", file=sys.stderr)
if 星文 is None:
    sys.exit("〔外证未成〕SIMBAD 主站与镜像皆不通，箕宿距星之位取不到；NASA 之表已存于 " + 据 + "，稍后再跑即可。")
箕 = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r"^(\d{4})\|(\S+)", 星文, re.M)}

if 箕.keys() != 年代.keys():
    sys.exit("〔外证未成〕SIMBAD 未返回四个年代的完整星位，请核对数据目录。")

月名 = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
def 历日(Y, M, D):
    a = (14 - M) // 12; y = Y + 4800 - a; m = M + 12 * a - 3
    j = D + (153 * m + 2) // 5 + 365 * y + y // 4
    return j - 32083 if Y < 1582 else j - y // 100 + y // 400 - 32045
京師 = 7 + 46 / 60                                # 大都 116.4°E 地方平时 − UT
甲子對齊 = 49                                     # 干支序 ＝ (儒略日号 ＋ 49) mod 60

def 读朔(文):
    出 = []; 年 = None
    for l in 文.split("\n"):
        m = re.match(r"^\s{0,2}(-?\d{3,4})\s", l)
        if m and "Year" not in l: 年 = int(m.group(1))
        if 年 is None: continue
        for mm in re.finditer(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(\d{1,2})\s+(\d\d):(\d\d)", l):
            if 8 <= mm.start() < 22:
                出.append(历日(年, 月名[mm.group(1)], int(mm.group(2))) + (int(mm.group(3)) + int(mm.group(4)) / 60 + 京師) / 24)
    return sorted(出)
def 读食(文):
    出 = []
    for m in re.finditer(r"^\d{5}\s+(-?\d+)\s+(\w{3})\s+(\d\d)\s+(\d\d):(\d\d):(\d\d)\s+(-?\d+)\s+-?\d+\s+\d+\s+(\S+)\s+\S+\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)",
                         re.sub(r"<[^>]*>", "", 文), re.M):
        td = int(m.group(4)) + int(m.group(5)) / 60 + int(m.group(6)) / 3600
        出.append((int(m.group(1)), 历日(int(m.group(1)), 月名[m.group(2)], int(m.group(3))) + (td - int(m.group(7)) / 3600 + 京師) / 24,
                   m.group(8), int(m.group(7))))
    return 出
真朔 = 读朔(月相["1201"]) + 读朔(月相["1301"]); 今朔 = 读朔(月相["2001"])
诸食 = []
for 年段, 文 in 月食.items():
    记录 = 读食(文)
    首年, 末年 = map(int, 年段.split("-"))
    if {项[0] for 项 in 记录} != set(range(首年, 末年 + 1)):
        sys.exit(f"〔外证未成〕月食表 {年段} 有年份缺失或越界")
    诸食.extend(记录)
ΔT点 = sorted((y, d) for y, _, _, d in 诸食)
def ΔT(y):
    lo = max((p for p in ΔT点 if p[0] <= y), default=ΔT点[0]); hi = min((p for p in ΔT点 if p[0] >= y), default=ΔT点[-1])
    return lo[1] if hi[0] == lo[0] else lo[1] + (hi[1] - lo[1]) * (y - lo[0]) / (hi[0] - lo[0])
def 日视黄经(jde):
    T = (jde - 2451545.0) / 36525
    L0 = 280.46646 + 36000.76983 * T + 0.0003032 * T * T
    M = math.radians(357.52911 + 35999.05029 * T - 0.0001537 * T * T)
    C = ((1.914602 - 0.004817 * T - 0.000014 * T * T) * math.sin(M) + (0.019993 - 0.000101 * T) * math.sin(2 * M) + 0.000289 * math.sin(3 * M))
    return (L0 + C - 0.00569 - 0.00478 * math.sin(math.radians(125.04 - 1934.136 * T))) % 360
def 规(x, p=360.0):
    x %= p; return x - p if x > p / 2 else x
def 真冬至(Y):
    a = 历日(Y, 12, 5) - 0.5; b = a + 25
    for _ in range(60):
        m = (a + b) / 2
        if 规(日视黄经(m) - 270) < 0: a = m
        else: b = m
    return m + 0.5 - ΔT(Y) / 86400 + 京師 / 24

def 载(路):
    sp = u.spec_from_file_location("m", 路); m = u.module_from_spec(sp)
    with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(m)
    return m
def 甲子日(授, 年):
    日, _, _, _ = 授.天正經朔(年); 基 = 历日(年 - 1, 12, 1)
    return min((j for j in range(基 - 45, 基 + 30) if (j + 甲子對齊) % 60 == 日), key=lambda j: abs(j - 基)) - 日
def 预报年(段):
    # 一卷从前冬起。多算首尾各一卷，年界由外表决定。
    return range(段.start - 1, 段.stop + 1)

def 朔差(授, 段, 真, 换算=None):
    # 月相表按 UT 列年，读朔已把时刻换成京师地方平时。
    首 = 历日(段.start, 1, 1) + 京師 / 24
    末 = 历日(段.stop, 1, 1) + 京師 / 24
    靶 = [t for t in 真 if 首 <= t < 末]
    if not 靶 or 靶[0] - 首 > 31 or 末 - 靶[-1] > 31 or any(
            not 28 < 后 - 前 < 31 for 前, 后 in zip(靶, 靶[1:])):
        raise ValueError("月相表缺朔或次序异常，请复核摘录")
    出 = []; 见 = set()
    for 年 in 预报年(段):
        甲 = 甲子日(授, 年)
        for s in 授.定朔(年, 13):
            t = 甲 + (s["定"] if 换算 is None else 换算(授, s)) / 授.日周
            if not 首 - 1.5 <= t <= 末 + 1.5: continue
            k = min(range(len(靶)), key=lambda i: abs(靶[i] - t))
            if k in 见 or abs(靶[k] - t) > 1.5: continue
            见.add(k); 出.append((t - 靶[k]) * 24)
    if len(见) != len(靶):
        raise ValueError(f"定朔配对不全，命中 {len(见)}／{len(靶)}")
    return 出

def 冬差(授, 段):
    出 = []
    for Y in 段:
        日序, 分 = 授.天正冬至(Y + 1); 基 = 真冬至(Y)
        J = min((j for j in range(int(基) - 40, int(基) + 40) if (j + 甲子對齊) % 60 == 日序), key=lambda j: abs(j + 分 / 10000 - 基))
        出.append((J + 分 / 10000 - 基) * 24)
    return 出
def 箕差(授):
    表 = 授.赤道宿度; 周 = sum(d for _, d in 表); 积 = {}; t = 0
    for k, d in 表: 积[k] = t; t += d
    位 = (积["箕"] - (积["虚"] + 6.0)) % 周
    return {y: 规(授.冬至赤道日度(y + 1)[0] - 位, 周) * 360 / 周 - 规(270.0 - ra) for y, ra in sorted(箕.items())}
def 食差(授, 段):
    # 以 NASA 表中标注的年份、食类取样，不以预报首末截断分母。
    本影 = [x for x in 诸食 if x[0] in 段 and x[2][0] in "TP"]
    if not 本影: raise ValueError("指定年代未读到本影食")
    预 = []
    for 年 in 预报年(段):
        甲 = 甲子日(授, 年); 朔 = 授.定朔(年, 13)
        for r in 授.交食(年, 13):
            if not r["望"] or r.get("食分", 0) <= 0: continue
            近 = 甲 + 朔[r["月"] - 1]["經"] / 10000 + 14.77
            q = round((近 - 甲 - r["日"]) / 60); 预.append(甲 + 60 * q + r["日"] + r["甚分"] / 10000)
    预 = sorted(set(round(x, 3) for x in 预))
    中 = []
    for _, 时, _, _ in 本影:
        if not 预: break
        差 = min(预, key=lambda p: abs(p - 时)) - 时
        if abs(差) < 1.5:
            中.append(差 * 24)
    return len(本影), 中
def 统(v):
    if not v: return "无命中，误差未验"
    return f"均 {sum(v)/len(v):+.2f}　均方根 {math.sqrt(sum(x*x for x in v)/len(v)):.3f}"

原 = 载(os.path.join(根, "..", "..", "授时历py", "授時歷七章.py"))
今 = 载(os.path.join(根, "..", "py", "授時歷今修.py"))
print("授時歷今修 · 外证（原文 ｜ 今修；单位：时，箕差为今度）\n")
for 题, 段, 真 in (("定朔 1205–1395", range(1205, 1396), 真朔), ("定朔 2002–2030", range(2002, 2031), 今朔)):
    原差, 今差 = 朔差(原, 段, 真), 朔差(今, 段, 真)
    print(f"{题}（NASA {len(原差)} 朔）：原文 {统(原差)} ｜ 今修 {统(今差)}")
for 题, 段 in (("冬至 公元1–280", range(1, 281)), ("冬至 1201–1400", range(1201, 1401)), ("冬至 1650–1700", range(1650, 1701)),
               ("冬至 1800–1850", range(1800, 1851)), ("冬至 2001–2030", range(2001, 2031))):
    print(f"{题}：原文 {统(冬差(原, 段))} ｜ 今修 {统(冬差(今, 段))}")
a, b = 箕差(原), 箕差(今)
print("冬至点距箕：" + "　".join(f"{y} 原 {a[y]:+.3f} 今 {b[y]:+.3f}" for y in a))
n, 中原 = 食差(原, range(1205, 1396)); _, 中今 = 食差(今, range(1205, 1396))
print(f"月食 1205–1395（NASA 本影 {n}）：原文 报中 {len(中原)} 食甚 {统(中原)} ｜ 今修 报中 {len(中今)} 食甚 {统(中今)}")
if not 中原 or not 中今: sys.exit("〔外证未成〕有版本未命中任何本影食")

# 保持同版的经朔、盈缩差、迟疾差、根数不动。只换角度折成时分的办法。
# 复原侧直接差分相邻两限，与原文版引擎的展开式交叉核算。
def 两差(朔):
    日差, 盈缩 = 朔["盈縮"]
    月差, 迟疾 = 朔["遲疾"]
    return (日差 if 盈缩 == "盈" else -日差) + (月差 if 迟疾 == "遲" else -月差)

def 按相对行度(授, 朔):
    return 朔["經"] + 两差(朔) * 授.日周 / (朔["行度"] - 1)

def 按逐限月行(授, 朔):
    轉 = 朔["轉歷"] % 授.轉終分
    歷 = 轉 % 授.轉中
    月行 = 1.0962
    if not 81 * 820 <= 歷 < 86 * 820:
        初 = 歷 < 81 * 820
        限 = (歷 if 初 else 授.轉中 - 歷) / 820
        def 差度(序):
            率 = 授.遲疾
            return (率["定差"] - (率["立差"] * 序 + 率["平差"]) * 序) * 序 / 1e8
        损益 = 差度(限 + 1) - 差度(限)
        月行 += 损益 if (轉 < 授.轉中) == 初 else -损益
    return 朔["經"] + 两差(朔) * 820 / 月行

print("\n定朔换算对照（各版分别固定根数和两差，均方根单位为分钟）")
for 版名, 授, 现法 in (("原文", 原, 按逐限月行), ("今修", 今, 按相对行度)):
    for 段, 真 in ((range(1205, 1396), 真朔), (range(2002, 2031), 今朔)):
        for 年 in 预报年(段):
            for 朔 in 授.定朔(年, 13):
                if not math.isclose(现法(授, 朔), 朔["定"], abs_tol=1e-7, rel_tol=0):
                    raise ValueError(f"{版名} {年} 朔序{朔['序']}，独立换算与实跑不合")
        数 = []
        for 法 in (按相对行度, 按逐限月行):
            差列 = 朔差(授, 段, 真, 法)
            数.append(math.sqrt(sum(差 ** 2 for 差 in 差列) / len(差列)) * 60)
        print(f"{版名} {段.start}–{段.stop-1}　相对行度 {数[0]:.2f}　逐限月行 {数[1]:.2f}")

def 复核世祖行用段():
    """本纪有载的月份与全段所有朔分别计数，按地方日核对，保留时刻差。"""
    import runpy
    对拍 = runpy.run_path(os.path.join(根, "..", "..", "本紀朔", "本紀朔·对拍.py"))
    记录 = [条 for 条 in 对拍["载靶"]() if 条["帝"] == "世祖" and 条["年"]
          and 18 <= 条["年"] <= 31 and 条["月"]]
    史 = {(1263 + 条["年"], "閏" if 条["閏"] else "", 条["月"]): 条["g"] for 条 in 记录}
    if not 记录 or len(史) != len(记录):
        raise ValueError("世祖行用段缺记或月名重复")
    见 = set()
    全差, 史差, 异日 = [], [], []
    三合 = 0
    for 年 in range(1281, 1295):
        甲 = 甲子日(原, 年)
        for (闰, 月), 分 in 原.年内月朔(年).items():
            推 = 甲 + 分 / 原.日周
            表 = min(真朔, key=lambda 时: abs(时 - 推))
            if 表 in 见 or abs(推 - 表) > 1.5:
                raise ValueError(f"{年} {闰}{月}月，月相配对重复或越界")
            见.add(表)
            全差.append((推 - 表) * 1440)
            if int(推) != int(表):
                异日.append(f"{年} {闰}{月}月")
            史日 = 史.get((年, 闰, 月))
            if 史日:
                史差.append(全差[-1])
                三合 += (int(推) == int(表) and 史日 == 原.干支(int(表) + 甲子對齊))
    if len(史差) != len(史) or 见 != {朔 for 朔 in 真朔 if min(见) <= 朔 <= max(见)}:
        raise ValueError("本纪有缺月或 NASA 朔序未连续配对")
    print("\n世祖至元十八至三十一年（1281 正月至 1294 年末，大都地方平时，时差单位为分钟）")
    print(f"有载的可系月记录　本纪、原文版、NASA 三方同日 {三合}／{len(史差)}　原文版较表 {统(史差)}")
    print(f"全部月朔　原文版与 NASA 同日 {len(全差)-len(异日)}／{len(全差)}　原文版较表 {统(全差)}")
    if 异日:
        print("原文版与 NASA 异日　" + "、".join(异日))

复核世祖行用段()
