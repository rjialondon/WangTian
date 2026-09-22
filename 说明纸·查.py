# -*- coding: utf-8 -*-
"""说明纸·查 —— 四版说明纸上所称之数，合不合当下之实。

〔何以立此器·0922 人令「整理四个语言的说明纸吧，应该是很陈旧了」〕
  一查果然：四纸之对拍印皆停在 0920 之 `3b27e304`（其时已易两轮）·
  三纸尚写着本观自己的讹字「**週**天度」·
  而「自洽 N 条」一项 —— **四张纸写了四个数（80／82／80／68），说的却是同一件事**，
  以一把尺子实量，三版皆 78、py 70。

  **写死之数三日即朽，而纸不会自己喊疼。**
  码有内查守着，纸一向没有 —— 於是纸与码分了家，而读纸的人不知道。

〔此器只问机器能问者〕纸上之**数**与**印**合不合实。
  **它问不了文义、读法、该不该那样写** —— 那些仍须人读。

〔不数「自洽之条」〕此数依尺而异（见上），故纸上今不复写死其数，
  本器亦不问之 —— **不可问之事，不立为闸**。

用法：python3 说明纸·查.py        → 逐纸报，有不合则 exit 1
"""
import os, re, subprocess, sys, tempfile

根 = os.path.dirname(os.path.abspath(__file__))
纸 = [("rust", "授时历rust/说明.md"), ("cpp", "授时历cpp/说明.md"),
      ("c", "授时历c/说明.md"), ("py", "授时历py/授時歷·代码化说明.md")]


def 实():
    """当下之实 —— 皆实跑所得，不取纸上之数。"""
    d = tempfile.mkdtemp()
    subprocess.run(["rustc", "--edition", "2021", "-O", "主.rs", "-o", d + "/r"],
                   cwd=os.path.join(根, "授时历rust"), capture_output=True)
    o = subprocess.run([d + "/r", "--对拍"], capture_output=True,
                       cwd=os.path.join(根, "授时历rust")).stdout
    p = subprocess.run([d + "/r", "--補拍"], capture_output=True,
                       cwd=os.path.join(根, "授时历rust")).stdout
    import hashlib
    主 = hashlib.md5(subprocess.run(["sort"], input=o, capture_output=True).stdout).hexdigest()
    補 = hashlib.md5(p).hexdigest()
    return {"主印": 主[:12], "補印": 補[:12],
            "主行": len(o.decode().rstrip("\n").split("\n")),
            "補行": len(p.decode().rstrip("\n").split("\n"))}


def 块数(路, 符):
    校 = re.compile(r"（\s*＊[^）]*）")
    o = set()
    for l in open(os.path.join(根, 路), encoding="utf-8"):
        m = re.match(re.escape(符) + r"〔原\s*(\d+)〕(.*)", l.strip())
        if m: o.add((m.group(1), 校.sub("", m.group(2)).strip()))
    return len(o)


R = 实()
源 = dict(rust=("授时历rust/授時歷.rs", "//"), py=("授时历py/授時歷七章.py", "#"),
          cpp=("授时历cpp/授時歷.hpp", "//"), c=("授时历c/授時歷.c", "//"))
坏 = 0
print("说明纸·查 ── 纸上所称之数，合当下之实否")
print(f"  〔实〕主对拍 {R['主行']} 行 md5 {R['主印']}　補拍 {R['補行']} 行 md5 {R['補印']}"
      f"　〔原〕之块 各版 {块数(*源['rust'])}")
for 版, 路 in 纸:
    t = open(os.path.join(根, 路), encoding="utf-8").read()
    病 = []
    # 一·对拍之印 —— 纸上须有今印，且不得把旧印当作现役
    if R["主印"] not in t: 病.append(f"未见今之主印 {R['主印']}")
    if R["補印"] not in t: 病.append(f"未见今之補印 {R['補印']}")
    # 〔旧印非病〕旧印列于「印之三易」之表中係**存拙**，当留；
    #   但若其上无「存拙」之标，即是拿旧印充现役。
    # 〔0922 两立两收·存拙〕本器之判收窄过两次：
    #   初版：「其前三百字内有无『存拙』」—— 而纸上明言「**`交應秒` → `交應`**」者
    #     因三百字内无「存拙」二字而被判为坏。
    #   二版：改以同一行内有无「旧名之标」（存拙／已废／→…）判之 —— 仍不成：
    #     「印之三易」之表其行只有日与印，一个字也没有；
    #     而「本码原有一率名『半歲周度』…名实不副」一行，「名实不副」四字不在我的词表里。
    #   **两次都是在补词表 —— 补词表永远补不完，因为同一件事有无数种说法。**
    #   三版（今）：**不认词，认这一行在说什么** ——
    #     ① 旧印：其行若是「日 ＋ 印」之表行（`| 0919 |`），即是纪年之表，非现役之称。
    #     ② 旧名：其行若**同时出现今名**（週天↔周天·交應秒↔交應·半歲周度↔半周天），
    #        即是在说「此改为彼」，非以旧名称现役。
    #   **判其意，不判其字。**
    _表行 = re.compile(r"^>?\s*\|\s*0[0-9]{3}\s*\|")
    _标 = re.compile(r"存拙|已废|已廢|原名|原作|旧名|舊名|初立|印之三易")
    for 旧 in ("3b27e3045f71", "2871784d81cc", "3bebeab0e609", "255977fbf8a2"):
        for l in t.split("\n"):
            if 旧 in l and not _表行.match(l.strip()) and not _标.search(l):
                病.append(f"旧印 {旧} 无纪年之标（疑充现役）：{l.strip()[:50]}")
    # 二·本观之讹字与已废之名，不得以**现役**之姿复现
    #    〔今名同现于一行者，係在说「此改为彼」，非病〕
    for 词, 今, 由 in (("週天", "周天", "此係本观之讹 —— 正本曆志段「周」八十见、「週」零见"),
                       ("交應秒", "交應", "0922 已从正本改作「交應」"),
                       ("半歲周度", "半周天", "此名已废 —— 其数是半周天，名实不副")):
        for l in t.split("\n"):
            if 词 in l and 今 not in l.replace(词, "") and not _标.search(l):
                病.append(f"「{词}」以现役之姿复现（{由}）：{l.strip()[:50]}")
    # 三·五层既立，纸上须书之（免读者仍以为只有〔原〕〔白〕）
    if "五层" not in t and "五層" not in t: 病.append("未书五层制")
    if 病:
        坏 += 1
        print(f"  ❗ {版:5} {路}")
        for x in dict.fromkeys(病): print(f"       {x}")
    else:
        print(f"  ✅ {版:5} 纸上之印与名合实")
print(f"\n  ── {len(纸)-坏}／{len(纸)} 纸合实 ──")
print("  〔此器之限〕它只问纸上之**数**与**名**；**文义、读法、该不该那样写，它问不了。**")
sys.exit(1 if 坏 else 0)
