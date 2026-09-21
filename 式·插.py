# -*- coding: utf-8 -*-
"""式·插 —— 将 歷經·式.tsv 之式插入码中，令一术之内五层俱全。

〔何以立此器·0921 人问〕人问：「每个各自部件内，有原文，有公式，有白话，
  有代码，有句的注释 —— 是这个样子么？」一核乃知**不是**：
  码内只有〔原〕〔白〕与码，**式在 歷經·式.tsv 一件之中，不在码内**。
  盖 0920 立式时按「式只写一遍，机器自其形求值」设计，式·验.py 径读 TSV，
  故式未曾入码。**今补之：式亦入码，而其源仍只一处（TSV），此器自 TSV 生之。**

〔一术之五层〕
  〔經〕术之全文（函首所引）· **〔式〕其算之符号式（本器所插）** ·
  〔原〕逐句之古文（挂元史行号）·〔白〕其今语 · 码

〔式之源只一处〕本器**不写式**，只自 `歷經·式.tsv` 取而插之 ——
  改式只改 TSV，重跑此器即可。**故式在码内与在 TSV 内永不相歧**（内查有条验之）。

用法：python3 式·插.py --rust        → 插入 授时历rust/授時歷.rs（幂等：有则换，无则立）
      python3 式·插.py --rust --示   → 只印其将插之文，不动文件
"""
import os, re, sys, collections
根 = os.path.dirname(os.path.abspath(__file__))

式 = collections.defaultdict(list)
for l in open(os.path.join(根, "歷經·式.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    f = l.rstrip("\n").split("\t")
    if len(f) >= 3 and f[0].strip().isdigit():
        式[int(f[0])].append((f[1].strip(), f[2].strip(), (f[3] if len(f) > 3 else "").strip()))

标 = "//〔式〕"
尾 = "//  〔式之源在 歷經·式.tsv，本行由 式·插.py 所生 —— 改式只改 TSV〕"

def 挂(路, 符="//"):
    L = open(路, encoding="utf-8").read().split("\n")
    # 一·先去旧插之块（幂等）
    出 = []; i = 0
    while i < len(L):
        if L[i].lstrip().startswith(符 + "〔式〕"):
            while i < len(L) and (L[i].lstrip().startswith(符 + "〔式〕")
                                  or L[i].lstrip().startswith(符 + "  ")
                                  or L[i].lstrip().startswith(符 + "  〔式之源")):
                i += 1
            continue
        出.append(L[i]); i += 1
    L = 出
    # 二·逐函定其元史行，插其式
    # 〔一式只挂一函·且挂其区间最窄者〕多函之首注常挂同一术之锚
    #   （如 入盈縮 之注挂 23453-23466 整段，遂把 盈縮差 之式先抢了）。
    #   故二规：① 一式只挂一函；② 先尽区间窄者，後及宽者。
    #   又：**式插于 `pub fn` 之後第一行**（函之内），不插于其前 ——
    #   插于前则落在上一函之尾，读者必误。
    def 区於(k0):
        区 = []
        for j in range(k0 - 1, max(-1, k0 - 32), -1):
            t = L[j].strip()
            if t.startswith(("///", "//")):
                for x in re.finditer(r"元史:(\d+)(?:-(\d+))?", L[j]):
                    a = int(x.group(1)); b = int(x.group(2) or a)
                    区.append((a, b))
            elif t: break
        return 区

    函位 = [(i, m.group(1), 区於(i)) for i, l in enumerate(L)
            if (m := re.match(r"^pub fn ([一-鿿\w]+)", l))]
    # 〔何函收何式〕**式 → 术 → 函**，三段直对，不走行号区间。
    #   〔0921 实证·三改乃定〕
    #     一改：窗 ±12 → 118 式插成 532 条（一式挂数函）。
    #     二改：改用「函首注之 元史:A-B 区间含式之行」→ 仍只 59／91 术函有式 ——
    #       真因係**函之锚未必是术之首行**（次氣 锚 23362 而术首 23361；
    #       遲疾差 锚 23725-23729 而术首 23724）。
    #     三改（今）：**式之行号 93／98 正是其术之首行** —— 故
    #       ① 式 → 术：以「行号不大于式之行之最後一术」定之（歷經原文.tsv）；
    #       ② 术 → 函：自 歷經·术码对照.tsv 直取（一术数函者，其式各挂）。
    #     **不再靠函首之注去猜。**
    术行 = []
    for l in open(os.path.join(根, "歷經原文.tsv"), encoding="utf-8"):
        if l.startswith("#"): continue
        f = l.rstrip("\n").split("\t")
        if len(f) > 2 and f[2].strip() and f[1].strip().isdigit():
            术行.append((int(f[1]), f[2].strip()))
    术行.sort()
    # 〔0921 正一误·按名索物〕**术名不唯一**：「求盈縮差」正本两见
    #   （步日躔第三 23457 · 步五星第七 24176）。旧法以术名为键，两术之四函并作一串，
    #   於是日躔之二函挂上了五星之式，五星之二函挂上了日躔之式 —— **四函皆挂四式**。
    #   今改：对照表按其序与 术行 之同名者一对一相配，键改作**行号**。
    #   〔同病三例：0920 cpp 切函按名索物·今 經·插·今 式·插。**按名索物，遇重名即错。**〕
    import collections as _c
    _名序 = _c.Counter(); _同名 = _c.defaultdict(list)
    for _行, _名 in 术行: _同名[_名].append(_行)
    行之函 = {}
    for l in open(os.path.join(根, "歷經·术码对照.tsv"), encoding="utf-8"):
        if l.startswith("#"): continue
        f = l.rstrip("\n").split("\t")
        if not (len(f) > 2 and f[2].strip() and f[0].strip().isdigit()): continue
        名 = f[2].strip(); k = _名序[名]; _名序[名] += 1
        if k >= len(_同名[名]): continue
        行 = _同名[名][k]
        if len(f) > 3 and f[3].strip():
            行之函[行] = [n.split("〔")[0].strip() for n in f[3].split("／")]
        elif len(f) > 4 and f[4].strip():
            行之函[行] = [f[4].split("〔")[0].strip()]
        else:
            行之函[行] = []
    位之名 = {i: 名 for i, 名, _ in 函位}
    名之位 = {名: i for i, 名, _ in 函位}

    # 〔具名之归·二条〕二式不由「式→术→函」所及，各具名归之并书其由：
    #   `距算` —— 其行 23337 在歷經首术（23356 推天正冬至）之前，本非某术之式，
    #             乃七章所共用之基 —— 归 距算() 函。
    #   `求諸段日率…` —— 其术「求諸段日率度率」无专函（含于 段目〔數表〕），
    #             故其式无函可归 —— 归 諸段平行分()（用段目之数者，此函最先）。
    具名 = {"距算": "距算", "求諸段日率": "諸段平行分"}
    派 = {}
    无归 = []
    for k in sorted(式):
        for 项 in 式[k]:
            名 = 项[0]
            g = next((v for kk, v in 具名.items() if 名.startswith(kk)), None)
            if g and g in 名之位:
                派.setdefault(名之位[g], []).append(项); continue
            前 = [t for t in 术行 if t[0] <= k]
            fs = [名之位[n] for n in 行之函.get(前[-1][0], []) if n in 名之位] if 前 else []
            if not fs: 无归.append(名); continue
            for i in fs: 派.setdefault(i, []).append(项)
    if 无归: print(f"  〔无归之式 {len(无归)}〕{'·'.join(无归[:8])}")
    # 〔单行之函·式插其前〕`pub fn f(..) -> T { .. }` 一行成函者，
    #   若插于其後即落在函外（读者必误）。故单行者插其**前**，多行者插其**内**。
    单行 = {i for i, l in enumerate(L)
            if re.match(r"^pub fn ", l) and l.rstrip().endswith("}")}
    插 = 0; 出 = []
    for i, l in enumerate(L):
        if i in 派 and i in 单行:
            缩 = ""
            for 式名, 式文, 域 in 派[i]:
                出.append(f"{缩}{符}〔式〕{式名}：{式文}")
                if 域: 出.append(f"{缩}{符}       〔域〕{域}")
                插 += 1
            出.append(f"{缩}{符}  〔式之源在 歷經·式.tsv，本行由 式·插.py 所生 —— 改式只改 TSV〕")
            出.append(l); continue
        出.append(l)
        if i in 派 and i not in 单行:
            for 式名, 式文, 域 in 派[i]:
                出.append(f"    {符}〔式〕{式名}：{式文}")
                if 域: 出.append(f"    {符}       〔域〕{域}")
                插 += 1
            出.append(f"    {符}  〔式之源在 歷經·式.tsv，本行由 式·插.py 所生 —— 改式只改 TSV〕")
    return "\n".join(出), 插


# ═══ 式之總目 —— 头部之一节 ══════════════════════════════════════
def 總目():
    """生「式之總目」：118 式一次摆齐，按元史行序，分七章。

    〔何以要此目〕头部已有「唤之依賴鏈」，其所便者係**读依赖**；
      而治算者所要者係**一次看全部式子** —— 不然他须在二千九百行中翻检。
      头部导读自许「治算者读〔式〕」，此目正为践其言。
    〔其源亦只一处〕同函内之式，皆自 歷經·式.tsv 生，故二处永不相歧。"""
    章界 = [("步氣朔第一", 23336), ("步發斂第二", 23378), ("步日躔第三", 23443),
            ("步月離第四", 23670), ("步中星第五", 23847), ("步交會第六", 23893),
            ("步五星第七", 24015), ("〔終〕", 24300)]
    汉 = dict(zip([c for c, _ in 章界[:-1]], "一二三四五六七"))
    def 章之(n):
        for i in range(len(章界) - 1):
            if 章界[i][1] <= n < 章界[i + 1][1]: return 章界[i][0]
        return None
    行 = []; 加 = 行.append
    n式 = sum(len(v) for v in 式.values())
    加("//  ╔══《式之總目》═════════════════════════════════════════════════════════╗")
    加(f"//  ║  歷經 {n式} 式 · 總目 —— 諸术之算，以符号一次摆齐                      ║")
    加("//  ╚══════════════════════════════════════════════════════════════════════╝")
    加("//")
    加("//  〔此目何用〕**治算者可不读一句古文，径看此目。**")
    加("//    頭部另有「唤之依賴鏈」，其所便者係读依赖；此目所便者係**一次看全部式子**。")
    加("//    式亦各在其术之函内（同文），此处只是聚而观之。")
    加("//")
    加("//  〔式之所用之算子〕十三子，见 歷經·算子.tsv：")
    加("//    滿去(X,M)＝X 滿 M 去之　約(X,法)＝X÷法　累加(起,n,策)　反減(X,M)＝M−X")
    加("//    初末限(x,限,M)　招差(立,平,定,L)　收(x)＝四舍五入　退位/進位(x,n)")
    加("//    開方(x)　内外(X,δ,内)　號(v,正)　盈加縮減(X,差,盈)")
    加("//    ⌊⌋ 取整 · ｜｜ 取絶 · · 乘 · ＝ 等 —— 皆算書通语，非本观所造（見 算語·回执.txt）。")
    加("//")
    加("//  〔各欄〕元史行 · 式名 · 式 · 〔域〕其变量之域（式·验.py 於此域内逐点验之）")
    加("//")
    章今 = None
    for k in sorted(式):
        c = 章之(k)
        if c != 章今:
            章今 = c
            加("//")
            加(f"//  ══ {汉.get(c,'〇')} · {c or '卷首'} " + "═" * max(2, 54 - len(str(c or '')) * 2))
        for 名, 式文, 域 in 式[k]:
            加(f"//  {k}  {名}")
            加(f"//         {式文}")
            if 域: 加(f"//         〔域〕{域}")
    加("//")
    加(f"//  ── 計：{n式} 式 · 系于 {len(式)} 个元史行号 · 覆 93 术 " + "─" * 26)
    加("//  〔此目由 式·插.py 所生，勿手改〕式之源在 歷經·式.tsv；")
    加("//    改式只改 TSV，重跑 `python3 式·插.py --rust --目` 即可。")
    return "\n".join(行)

if "--rust" in sys.argv:
    p = os.path.join(根, "授时历rust/授時歷.rs")
    s, n = 挂(p)
    if "--目" in sys.argv:
        目 = 總目()
        头 = "//  ╔══════════════════════════════════════════════════════════════════════╗\n//  ║  歷經"
        尾 = "//    改式只改 TSV，重跑 `python3 式·插.py --rust --目` 即可。"
        头目 = "//  ╔══《式之總目》═════════════════════════════════════════════════════════╗"
        if 头目 in s:                             # 幂等：有则换（专标，不与術目相冲）
            a = s.index(头目); b = s.index(尾) + len(尾)
            s = s[:a] + 目 + s[b:]
        else:                                     # 未有 → 立于術目之後
            锚 = "//    改码之後重跑 `python3 術目·生.py --插rust` 即可，其判不隨手而動。"
            j = s.index(锚) + len(锚)
            s = s[:j] + "\n\n" + 目 + s[j:]
    if "--示" in sys.argv:
        print("\n".join(l for l in s.split("\n") if "〔式〕" in l))
    else:
        open(p, "w", encoding="utf-8").write(s)
    print(f"  ✅ rust 插式 {n} 条")
else:
    print(__doc__)
