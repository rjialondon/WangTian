# -*- coding: utf-8 -*-
"""所携古籍·来路·生 —— 本支所携之书，各自从何而来。**由器自各书卷首取，不手填。**

〔何以立此器·0922 开源前之收拾〕望天将开源。随仓所携之古籍，其**数字本**之来路
  决定其能否随仓发布、须附何许可。**来路不明者不可发；来路有限者须照其约。**
  0922 查得：
    · 尔雅.md 係 ctext 所出，ctext 之条款限其转载 —— 已挪出本支（人裁）
    · 九章算术.md 卷首只记「外网抓取」，**来路未明** —— 人裁「留着了，没大碍」，照留，而此表明书之
    · 另十四部无一器读之（唯另一题 十二星次.md 引之）—— 同挪出本支
  今所携者十二部，皆器所真读。

〔此表只录其卷首所自记，不下许可之断〕维基文库之文，其许可须照维基媒体之条款；
  他站所出者，须核其站之条款。**本器离线，不能核；故只摆其来路，判归人。**

用法：python3 所携古籍·来路·生.py > 所携古籍·来路.md
"""
import os, re
根 = os.path.dirname(os.path.abspath(__file__))
阁 = os.path.join(根, "藏经阁")
行 = []
for d, _, fs in sorted(os.walk(阁)):
    for f in sorted(fs):
        if not f.endswith(".md"): continue
        p = os.path.join(d, f)
        头 = open(p, encoding="utf-8").read().split("\n")[:12]
        def 取(键):
            # 〔0922 补一形〕卷首之记有二式：`> 来源：…`（引文块）与 `来源：…`（无引号）。
            #   初版只认前者，遂把 孙子算经·海岛算经 判作「来路未明」—— **器之漏，报出一个假的「未明」。**
            for l in 头:
                m = re.match(r">?\s*" + 键 + r"[：:]\s*(.*)", l)
                if m: return m.group(1).strip()
            return "—"
        源 = 取("来源")
        # 〔0922 换本〕新本卷首之「缘起」一行记其所替之旧本（引旧本「从多次 WebSearch 结果中整理」之语），
        #   係说旧本，不说本本 —— 判类时去之，否则把换来的全本又判回「拼」。
        全头 = "\n".join(l for l in 头 if not re.match(r">?\s*缘起[：:]", l))
        if re.search(r"WebSearch|搜索结果中整理", 全头):
            类 = "**拼自搜索之摘录（非全本转录）**"
        elif re.search(r"维基文库|wikisource", 源, re.I): 类 = "维基文库"
        elif re.search(r"kanripo|KR\d|bgc", 源, re.I): 类 = "Kanripo／BGC 精校本"
        elif re.search(r"ctext", 源, re.I): 类 = "**ctext（有转载之限）**"
        elif 源 in ("—", "外网抓取"): 类 = "**来路未明**"
        else: 类 = "他"
        行.append((os.path.relpath(p, 根), f[:-3], 类, 源, 取("朝代"), 取("公信级别"),
                  os.path.getsize(p) // 1024))
print("# 所携古籍 · 来路\n")
print("> 本表由 `所携古籍·来路·生.py` 自各书卷首取之，**不手填**。改书之後重跑即可。  ")
print("> **只录其卷首所自记，不下许可之断** —— 许可须照各来源之条款，判归人。\n")
print(f"本支所携 **{len(行)} 部**，合 {sum(x[6] for x in 行)//1024} M。皆器所真读（元史·明史·算經十部）。\n")
print("| 书 | 来路之类 | 卷首所记之来源 | 朝代 | 公信 | KB |")
print("|---|---|---|---|---|---|")
for 路, 名, 类, 源, 朝, 信, kb in 行:
    print(f"| {名} | {类} | {源} | {朝} | {信} | {kb} |")
未明 = [x[1] for x in 行 if "未明" in x[2]]
拼 = [x[1] for x in 行 if "拼自" in x[2]]
print("\n## 开源前须核之事\n")
from collections import Counter
for 类, n in Counter(x[2] for x in 行).most_common():
    print(f"- {类}：{n} 部")
if 未明: print(f"\n**来路未明者**：{'、'.join(未明)} —— 其卷首只记「外网抓取」。人裁 0922：「九章留着了，没大碍」。")
if 拼:
    print(f"\n**拼自搜索之摘录者**：{'、'.join(拼)} —— 其卷首记「维基文库有完整版本，但 WebFetch 无法访问（403）。"
          "以下内容从多次 WebSearch 结果中整理」。\n"
          "**此非全本之转录，係摘录之拼合**：其字未必全、其序未必原、其出处不止一站。"
          "而 `算語·校.py`·`引文·查.py` 皆读之 —— 凡以之为证者，其证之强弱当照此降一等。")
    # 〔其所撑者〕实算：算語之判中，**只靠**此类之书为证者几条 —— 由回执算，不手写
    _回 = os.path.join(根, "算語·回执.txt")
    if os.path.exists(_回):
        _孤 = 0
        for l in open(_回, encoding="utf-8"):
            书 = re.findall(r"([一-鿿]+?(?:算经|算經|九章|算術|算术))〔", l)
            if 书 and all(any(b.startswith(x[:2]) for x in 拼) for b in 书): _孤 += 1
        print(f"\n〔其所撑者·实算〕算語之判中**只靠**此{len(拼)}部为证者：**{_孤} 条**" +
              ("（皆另有他本同证，此二部只是陪证）。" if _孤 == 0 else " —— **此等判当降一等，或另求其证**。"))
print("\n〔0922 挪出本支者〕尔雅（ctext，有转载之限）· 另十四部无一器读者 —— 皆在观根 "
      "`山下客房/等待删除/望天开源前清理_20260922/`，删除之权归人。")
