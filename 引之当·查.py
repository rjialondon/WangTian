# -*- coding: utf-8 -*-
"""引之当·查 —— 问每一处〔原〕：**这句话该不该在这个函里**。

〔何以立此器 · 0921〕本支既有之器，验的都是「引得**真**不真」：
  `三行·查` 逐字比正本 ·`引文·查` 比十二书 —— 二者皆只问「正本有没有这句话」。
  0920 在 `黃道積度轉赤道` 栽过一次、0921 在 `赤道積度轉黃道` 与 `每日星行` 又栽两次：
  **所引之句字字皆真，而根本不是这个函的事。**
  当时自记「器验其引之真，不验其引之当」—— 今补此器，专问其当。

〔判法〕一函必属一术（自 歷經·术码对照.tsv）；一术必占正本之一段
  （自 歷經原文.tsv 之行 至 下一术之行）。函内之〔原 A〕，其 A 当落在本术之段内。
  落于段外者，三种可能，**器不判其孰是，只摆出来**：
    ① 引错了（如 命宿文挂到黃赤折算之函）
    ② 引得对而本该另立（如承前术之文，此函只是承用）
    ③ 一函兼数术（如 交食 之属）—— 故本器并列其所属之术与所引之术，令人自断。

〔此器之限〕它只问行号之归属，**不问文义**。段内之引未必皆当，段外之引未必皆误。
"""
import os, re, sys, collections

根 = os.path.dirname(os.path.abspath(__file__))

# ── 术之段：自 歷經原文.tsv，按行序，段止于次术之首行 ──
术列 = []
for l in open(os.path.join(根, "歷經原文.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    f = l.rstrip("\n").split("\t")
    if len(f) > 3 and f[2].strip() and f[1].strip().isdigit():
        术列.append([int(f[1]), f[2].strip(), None])
术列.sort()
for i in range(len(术列)):
    术列[i][2] = 术列[i + 1][0] - 1 if i + 1 < len(术列) else 24300

# ── 函之术：同名之术按次序一对一（见 經·插 之正） ──
_同名 = collections.defaultdict(list)
for 首, 名, 末 in 术列: _同名[名].append((首, 末))
_次 = collections.Counter()
函之术 = {}
for l in open(os.path.join(根, "歷經·术码对照.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    f = l.rstrip("\n").split("\t")
    if not (len(f) > 2 and f[2].strip() and f[0].strip().isdigit()): continue
    名 = f[2].strip(); k = _次[名]; _次[名] += 1
    if k >= len(_同名[名]): continue
    段 = _同名[名][k]
    fs = ([n.split("〔")[0].strip() for n in f[3].split("／")] if len(f) > 3 and f[3].strip()
          else [f[4].split("〔")[0].strip()] if len(f) > 4 and f[4].strip() else [])
    # 〔0921 自劾〕初稿作 `函之术[n] = (…)` —— **一函若兼数术，後者覆前者**，
    #   于是 食分（兼 求日食分秒·求月食分秒）、食所起、諸段增減差、遲疾差 四函
    #   皆被判作「引了别术之文」。**我刚在 經·插／式·插 修完按名索物，转手在本器又犯一遍。**
    #   今改：一函系其**诸术**，引落其任一术段之内即为当。
    for n in fs: 函之术.setdefault(n, []).append((名, 段[0], 段[1]))

标 = {"rust": ("授时历rust/授時歷.rs", "//", r"^pub fn ([一-鿿\w]+)\s*[(<]")}

版 = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "rust"
路, 符, 头 = 标[版]
L = open(os.path.join(根, 路), encoding="utf-8").read().split("\n")

# 〔免表〕段外而**已经人查、判为当**者，各书其由。免者只免其列，不免其记。
#   〔承前术之文〕元史诸术相承：後术用前术所定之量而不复定义，
#     落码时那一步必须在後术之内算出，故其古文只在前术。此非引错。
免 = {
  ("天正經朔", 23356): "推天正經朔之文用「通積」而不定义之（定义在前术 推天正冬至 23356"
                       "「加氣應為通積」）；码须于此算出通積，故挂前术之句。承前术之文，非引错。",
}
当, 不当, 无术, 他书, 免过, 无术目 = 0, [], 0, 0, 0, []
函, 术位 = None, None
for i, x in enumerate(L):
    m = re.match(头, x)
    if m:
        函 = m.group(1); 术位 = 函之术.get(函); continue  # 术位 ＝ [(术名,首,末)…]
    g = re.search(re.escape(符) + r"〔原\s*(?:([^\s:：]+)[:：])?(\d+)〕(.{0,30})", x.lstrip())
    if not g or 函 is None: continue
    # 〔只问元史之引〕挂明史等他书者，其行号非元史之轴，此器无从比，略之。
    if (g.group(1) or "元史") != "元史": 他书 += 1; continue
    if not 术位:
        # 〔0921 改·不默默跳过〕初法只计其数而不列之，遂令一块**五星定合之注
        #   杵在 逐候（七十二候）函内**一直无人知 —— 那十处之中藏着它。
        #   **器之「略去」，正是病之藏处。** 今逐一列出，判归人。
        无术 += 1; 无术目.append((i + 1, 函, int(g.group(2)), g.group(3).strip()))
        continue
    A = int(g.group(2))
    if (函, A) in 免: 免过 += 1; continue
    if any(首 <= A <= 末 for _, 首, 末 in 术位): 当 += 1
    else:
        其术 = next((f"{n}〔{a}〕" for a, n, b in 术列 if a <= A <= b), "?")
        所属 = "／".join(f"{n}〔{a}-{b}〕" for n, a, b in 术位)
        不当.append((i + 1, 函, 所属, A, 其术, g.group(3).strip()))

# ── 第二问·**函首所标之元史行，指的是本函之术否** ──
# 〔0921 立〕`引文·查` 验函首所引之**字**（比十二书逐字），**而其所标之行从无一器验之**。
#   一扫即得九处不合，其中 `五星盈縮差` 标 24206（那是 求諸段日率度率）、
#   `平合定積` 标 24224（那是 求諸段增減差之中段）—— **术名写对，行号全错**。
#   此係「纸上两处，只核了一处」之又一例。
首免 = {
  "差之加減": "其函首所述係南北差・東西差**加減号之出处**（23941-23948／23953-23957），"
              "非本函之术锚（本函之术係 求日食正交中交限度 23958）。故不以术段律之。",
}
首合, 首坏, 首无标 = 0, [], []
_函 = None
for i, x in enumerate(L):
    m = re.match(头, x)
    if not m: continue
    f = m.group(1)
    if f not in 函之术: continue
    j, 标 = i - 1, None
    while j >= 0 and L[j].startswith(符 * (3 if 符 == "/" else 1) if False else "///"):
        gg = re.search(r"元史:(\d+)(?:-(\d+))?", L[j])
        if gg: 标 = int(gg.group(1))
        j -= 1
    if f in 首免: continue
    if 标 is None: 首无标.append(f); continue
    if any(a <= 标 <= b for _, a, b in 函之术[f]): 首合 += 1
    else:
        其 = next((f"{n}〔{a}〕" for a, n, b in 术列 if a <= 标 <= b), "?")
        首坏.append((i + 1, f, 标, 其, "／".join(f"{n}〔{a}-{b}〕" for n, a, b in 函之术[f])))

print(f"引之当·查 ── {版}：〔原〕之行号落在本函所属之术段内否")
print(f"  术 {len(术列)}　有术之函 {len(函之术)}")
print(f"  所验之〔原〕{当 + len(不当)} 处　**段内 {当}**　**段外 {len(不当)}**"
      + (f"　〔函不属术者略去 {无术} 处〕" if 无术 else "")
      + (f"　〔他书之引略去 {他书} 处〕" if 他书 else "")
      + (f"　〔免 {免过} 处·已判为当〕" if 免过 else ""))
if 免:
    print("\n  ── 免表〔段外而已判为当者，各书其由〕──")
    for (f_, a_), 由 in sorted(免.items()):
        print(f"    `{f_}` ← 元史:{a_}　{由}")
if 不当:
    print("\n  ── 落于段外者 ──　〔器不判其孰是，只摆出来〕")
    for 行, f, 所属, A, 其术, 文 in 不当:
        print(f"    {版}:{行}　函 `{f}`　属术 {所属}")
        print(f"        而所引 {A} 在 {其术}　「{文}…」")

if 无术目:
    print("\n  ── 函不属术者所挂之〔原〕──　〔非术之函（助·具·表），其引当各有其由〕")
    for 行, f, A, 文 in 无术目:
        print(f"    {版}:{行}　`{f}` ← 元史:{A}　「{文}…」")
# ── 第三问·**函首所标之行界，整段皆在本函之术内否** ──
# 〔0921 立〕第二问只验其**首**行；而首在而尾出者，一读即得十七处 ——
#   `晝夜刻` 标 23870-23871 而其术止于 23870（23871 已是 求更點率 之头）·
#   `去極度` 标 23860-23865 而其术係 23857-23862 ……
#   **尾巴伸进下一术的头**，读者据之去翻正本，翻到的是别人家。
界免 = {
  "差之加減": "其函首所述係南北差・東西差加減号之出处，非本函之术锚（見上）。",
  "遲疾差_又術": "标 23730-23732 者，**又術一句之所在**，非全术之界（全术 23724-23732）。",
  "盈縮差_又術": "标 23467-23468 者，又術一句之所在（全术 23457-23466）。",
  "五星盈縮差_又術": "标 24186-24188 者，又術一句之所在（全术 24176-24188）。",
  "徑求合伏定日": "标 24268-24272 者，**夾注「徑求五星合伏定日」之所在**，非全术之界。",
}
界合, 界坏 = 0, []
for i, x in enumerate(L):
    m = re.match(头, x)
    if not m: continue
    f = m.group(1)
    if f not in 函之术 or f in 界免: continue
    j, 界 = i - 1, None
    while j >= 0 and L[j].startswith("///"):
        gg = re.search(r"元史:(\d+)-(\d+)", L[j])
        if gg: 界 = (int(gg.group(1)), int(gg.group(2)))
        j -= 1
    if 界 is None: continue
    甲 = min(a for _, a, _ in 函之术[f]); 乙 = max(b for _, _, b in 函之术[f])
    if 甲 <= 界[0] and 界[1] <= 乙: 界合 += 1
    else:
        其 = next((f"{n}〔{a}-{b}〕" for a, n, b in 术列 if a <= 界[1] <= b), "?")
        界坏.append((i + 1, f, 界, 甲, 乙, 其))

print(f"\n  ── 第二问·函首所标之元史行 ──")
print(f"  合 {首合}　**不合 {len(首坏)}**　"
      f"〔函首无元史行标者 {len(首无标)} —— 非病，只是未标〕"
      + (f"　〔免 {len(首免)} 处·已判〕" if 首免 else ""))
for 行, f, 标, 其, 属 in 首坏:
    print(f"    {版}:{行} `{f}` 标 元史:{标}（{其}）　而属 {属}")
for f_, 由 in sorted(首免.items()): print(f"    〔免〕`{f_}`　{由}")
print(f"\n  ── 第三问·函首所标之行界，整段在本术内否 ──")
print(f"  合 {界合}　**不合 {len(界坏)}**" + (f"　〔免 {len(界免)} 处·各有其由〕" if 界免 else ""))
for 行, f, 界, 甲, 乙, 其 in 界坏:
    print(f"    {版}:{行} `{f}` 标 {界[0]}-{界[1]}　而其术之界 {甲}-{乙}　尾落在 {其}")
for f_, 由 in sorted(界免.items()): print(f"    〔免〕`{f_}`　{由}")
sys.exit(0)
