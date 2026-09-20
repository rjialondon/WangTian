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
环.update(math=math, abs=abs, floor=math.floor, sqrt=math.sqrt, 歷=歷)

# ── 式之形 → 可求值之形（**同一条式，不另写一份**）──
上标 = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
def 译(式):
    s = re.sub(r"〔[^〕]*〕", "", 式)        # 式後可缀〔…〕之注，求值时去之
    
    # 〔0920 栽一次〕初版漏译全角「＋」，十一式一概「算不动」——
    #   **报的是 SyntaxError 而非「不合」，故一眼可辨係器病非式病。**
    #   此正是立器时该求的：读不到／算不动时，它报什么。
    for a, b in (("·", "*"), ("×", "*"), ("÷", "/"), ("−", "-"), ("–", "-"),
                 ("＋", "+"), ("＝", "="), ("（", "("), ("）", ")"),
                 ("　", " "), (" mod ", " % ")):
        s = s.replace(a, b)
    s = re.sub(r"⌊([^⌊⌋]*)⌋", r"floor(\1)", s)
    s = re.sub(r"√\(", "sqrt(", s)
    s = re.sub(r"｜([^｜]*)｜", r"abs(\1)", s)
    s = re.sub(r"([⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: "**" + m.group(1).translate(上标), s)
    return s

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

点数 = 200
random.seed(20260920)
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
        d = abs(l - r) / max(1.0, abs(r))
        if d > 最大: 最大, 坏 = d, {k: e[k] for k, *_ in ds}
    return 最大, 坏

if __name__ == "__main__":
    行列 = 读式()
    坏 = []
    print(f"式·验 ── 每式随机 {点数} 点，两边各算，比其相对差")
    for 号, 术, 式, 变, 码 in 行列:
        m, info = 验(式.split("＝", 1)[1] if "＝" in 式 else 式, 码, 变)
        ok = (m is not None and m <= 1e-12)
        if not ok: 坏.append((号, 术, 式, m, info))
        if "--列" in sys.argv or not ok:
            print(f"  {'✅' if ok else '❗'} {号:>5} {术:<14} 最大相对差 "
                  f"{('%.3g' % m) if m is not None else '—'}"
                  f"{'' if ok else '　' + str(info)[:70]}")
    print(f"\n  ── {len(行列)-len(坏)}／{len(行列)} 合 ──")
    if 坏:
        print("  〔式不合码，必是式错或码错，二者必有一错〕本器不替人判其谁错。")
    sys.exit(1 if 坏 else 0)
