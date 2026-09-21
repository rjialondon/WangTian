# -*- coding: utf-8 -*-
"""引文·查 —— 验四版**函首之引**逐字合正本。

〔何以立此器·0921〕铺注第八行时逮着一个字：正本作「距所求**曰**午中」，
  而四版函首之引皆写作「日」—— **悄悄改了一个字**。
  何以一直没人问它：`三行·查` 只验〔原 NNNNN〕之行，
  **函首所引之文从来不在任何器的验域之内** —— 而它恰是读者最先读到的东西。

〔所验者〕凡注块之内、挂 元史:NNNNN（或 明史:NNNNN）之锚、以「」括起之文，
  去其标点与 ** 之後，须逐字见于正本该锚之窗（锚前 2 行至锚後 20 行）。
  含「…」者，以…断之，其诸段须**依序**见于窗内。

〔不合者·二途〕**非改即免，免必具名书由** —— 照本观成规（见 内查.py 之〔免〕）。
  长红之验等于无验；一条免即是一条判断，不得以「忽略」了之。

用法：python3 引文·查.py          → 报其合否，不合则 exit 1
      python3 引文·查.py --详      → 并列已免之条与其由
"""
import os, re, sys

根 = os.path.dirname(os.path.abspath(__file__))
阁 = {"元史": "藏经阁/房/礼部/元史.md", "明史": "藏经阁/房/礼部/明史.md"}
版 = {"py": "授时历py/授時歷七章.py", "cpp": "授时历cpp/授時歷.hpp",
      "c": "授时历c/授時歷.c", "rust": "授时历rust/授時歷.rs"}
前窗, 後窗 = 2, 20          # 引文之首可在锚前（硬换行之故），故窗向前放二行
去 = re.compile(r"[\s，。、；：？！（）()「」『』·—\-*＊〔〕\[\]]")

# ── 免·须书其由 ────────────────────────────────────────────────
#   一条免即是一条判断，必留名并书其由。不得以「忽略」了之。
免 = {
  "白话加引号": "〔白话之引，非古文之引〕注中以「」括起今语者（如「那冬至落在哪个公民年」），"
              "係行文之需，非援引正本。**判据：其中有今字（那·几·公元·个·的）或阿拉伯数字。**",
}
今字 = re.compile(r"[那幾几個个的呢吗嘛麼么]|[0-9]")

def 读(p):
    q = os.path.join(根, p)
    return open(q, encoding="utf-8").read() if os.path.exists(q) else ""

正 = {}
for 书, p in 阁.items():
    t = 读(p)
    正[书] = (t.split("\n"), re.sub(去, "", t))

def 窗(书, n):
    L = 正[书][0]
    a = max(0, n - 1 - 前窗); b = min(len(L), n - 1 + 後窗)
    return re.sub(去, "", "".join(L[a:b]))

def 注块(行, 版名):
    """取注块：连续之注行为一块。返 [(首行号, 块文)]。"""
    标 = re.compile(r"^\s*(///|//|#|\*/|/\*|\*)")
    出, buf, 头 = [], [], None
    for i, l in enumerate(行, 1):
        if 标.match(l):
            if 头 is None: 头 = i
            s = re.sub(r"^\s*(///|//|#|/\*|\*/|\*)\s?", "", l)
            buf.append(s)
        else:
            if buf: 出.append((头, "".join(buf)))
            buf, 头 = [], None
    if buf: 出.append((头, "".join(buf)))
    return 出

锚 = re.compile(r"(元史|明史):(\d+)")
引 = re.compile(r"「([^「」]{8,400})」")

合 = 不合 = 已免 = 0
病, 免录 = [], []
for v, p in 版.items():
    行 = 读(p).split("\n")
    for 首, 块 in 注块(行, v):
        if "〔原" in 块: continue                 # 三行之〔原〕另有其验（三行·查）
        ms = list(锚.finditer(块))
        if not ms: continue
        for q in 引.finditer(块):
            s = q.group(1)
            if len(re.findall(r"[一-鿿]", s)) < 8: continue
            # 其锚：块内此引之前最近者；无则取块首之锚
            前 = [m for m in ms if m.end() <= q.start()]
            m = 前[-1] if 前 else ms[0]
            书, n = m.group(1), int(m.group(2))
            if 今字.search(s):
                已免 += 1; 免录.append((v, 首, 书, n, s[:40], "白话加引号")); continue
            W = 窗(书, n)
            段 = [re.sub(去, "", x) for x in s.split("…") if re.sub(去, "", x)]
            位, 通 = 0, True
            for x in 段:
                j = W.find(x, 位)
                if j < 0: 通 = False; break
                位 = j + len(x)
            if 通: 合 += 1
            else:
                不合 += 1
                缺 = next((x for x in 段 if x not in W), 段[0] if 段 else "")
                # 〔分其类〕引文若见于正本他处，则係**锚错行**；若全书皆无，则係**文有异**。
                全 = 正[书][1]
                位2, 通2 = 0, True
                for x in 段:
                    j = 全.find(x, 位2)
                    if j < 0: 通2 = False; break
                    位2 = j + len(x)
                类 = "锚错行" if 通2 else "文有异"
                if 通2:
                    # 求其真所在之行
                    j = 正[书][1].find(段[0]); 真 = None
                    acc = 0
                    for idx, l in enumerate(正[书][0], 1):
                        acc2 = acc + len(re.sub(去, "", l))
                        if acc <= j < acc2: 真 = idx; break
                        acc = acc2
                    类 = f"锚错行（真在 {书}:{真}）"
                病.append((v, 首, 书, n, s[:52], 缺[:24], 类))

print("引文·查 ── 四版**函首之引**逐字对正本（〔原〕之行另归 三行·查）")
print(f"  所验之引 {合+不合} 处　✅ 合 {合}　❗ 不合 {不合}　〔免 {已免} 处·白话加引号〕\n")
import collections
计 = collections.Counter(x[6].split("（")[0] for x in 病)
print("  〔不合者之分类〕", "　".join(f"{k} {v}" for k, v in 计.items()), "\n")
for v, i, 书, n, s, 缺, 类 in 病:
    print(f"  ❗ {v}:{i}　锚 {书}:{n}　**{类}**")
    print(f"       引：{s}")
    if 类 == "文有异": print(f"       全书无此段：{缺}")
if "--详" in sys.argv and 免录:
    print(f"\n  〔已免 {已免} 处〕其由：")
    for k, why in 免.items(): print(f"    · {k}：{why}")
    for v, i, 书, n, s, k in 免录[:40]: print(f"    {v}:{i}　{s}")
print(f"\n  ── {合}／{合+不合} 合 ──")
sys.exit(1 if 不合 else 0)
