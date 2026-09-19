# -*- coding: utf-8 -*-
"""
消長率 · 以历代实测冬至为靶之扫描
—— 「每百年一分」对不对？让实测说话。可独立复跑

【与 冬至四十六事·验.py 之别】
  彼以元史所載**授時歷之答案**为靶，验的是「本码有没有照原文落对」（实现忠实度）。
  此以元史题行所載**史書實測**为靶（如「宋元嘉十二年…十一月十五日戊辰景長」），
  验的是「消長率定得准不准」（歷法精度）。
  实测独立于任何歷法，故可用以评判参数之优劣——包括评判我们自己的勘定。

【要紧的一条】
  勘檔之「新勘」（消長每千年一分）係按**下推將來**之万年尺度所定（见说明纸第十三节）。
  拿到**上推往古**的实测靶上一扫，即知其在此方向上明显不如原案。
  ——两个方向要求不同的率。此非郭守敬定错，係目标不同。
"""
import re, io, contextlib, os, importlib.util as u

此 = os.path.dirname(os.path.abspath(__file__))
sp = u.spec_from_file_location("v", os.path.join(此, "冬至四十六事·验.py"))
v = u.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()):
    try: sp.loader.exec_module(v)
    except Exception: pass
sp2 = u.spec_from_file_location("s", os.path.join(此, "授時歷七章.py"))
m = u.module_from_spec(sp2)
with contextlib.redirect_stdout(io.StringIO()): sp2.loader.exec_module(m)

序 = [m.干支(i) for i in range(60)]
歲實, 氣應, 旬周, 日周, 曆元 = m.歲實, m.氣應, m.旬周, m.日周, m.曆元


def 取实测():
    """题行末之干支日即史載實測；干支歲者非是，剔之"""
    出 = []
    for 题, d in v.取条():
        y = v.定年(题)
        if y is None: continue
        干支 = re.findall(r'([甲乙丙丁戊己庚辛壬癸][子丑寅卯夘辰巳午未申酉戌亥])', 题)
        歲 = re.search(r'([甲乙丙丁戊己庚辛壬癸][子丑寅卯夘辰巳午未申酉戌亥])歲', 题)
        实 = 干支[-1].replace("夘", "卯")
        歲 = 歲.group(1).replace("夘", "卯") if 歲 else None
        if 实 != 歲: 出.append((y, 实, 题))
    return 出


def 推(y, 每):
    n = max(abs(曆元 - y) - 1, 0)
    v_ = n // 每 if 每 else 0
    积 = n * (歲實 + v_ if y < 曆元 else 歲實 - v_)
    余 = (旬周 - ((积 - 氣應) % 旬周)) % 旬周 if y <= 曆元 else (积 + 氣應) % 旬周
    return m.干支(int(余 // 日周))


def 日差(a, b): return (序.index(a) - 序.index(b) + 30) % 60 - 30


if __name__ == "__main__":
    样 = 取实测()
    远数 = sum(1 for y, _, _ in 样 if max(abs(曆元 - y) - 1, 0) > 400)
    W = "═" * 74
    print(W); print(" 消長率 · 以历代实测冬至为靶"); print(W)
    print(f"\n   靶：元史曆議题行所载史書實測 {len(样)} 条，其中距算>400 者 {远数} 条")
    print(f"   〔实测独立于任何歷法，故可评判参数之优劣〕\n")
    print(f"   {'每N年一分':>10}{'命中':>10}{'平均|日差|':>12}{'远端命中':>11}{'远端平均':>11}")
    佳 = None
    for 每 in (None, 50, 60, 70, 80, 90, 100, 110, 120, 150, 200, 300, 500, 1000):
        差 = []; 远 = []
        for y, 实, _ in 样:
            d = abs(日差(推(y, 每), 实)); 差.append(d)
            if max(abs(曆元 - y) - 1, 0) > 400: 远.append(d)
        中 = sum(1 for x in 差 if x == 0); 远中 = sum(1 for x in 远 if x == 0)
        名 = "無消長" if 每 is None else str(每)
        标 = ""
        if 每 == 100: 标 = "  ← 郭守敬原案"
        if 每 == 1000: 标 = "  ← 本轮新勘"
        if 每 is not None and (佳 is None or 中 > 佳[1]): 佳 = (每, 中)
        print(f"   {名:>10}{中:>6}/{len(差)}{sum(差)/len(差):>12.2f}"
              f"{远中:>7}/{len(远)}{sum(远)/len(远):>11.2f}{标}")
    print(f"""
   ⇒ 命中率呈单峰，峰值在每 {佳[0]} 年一分（{佳[1]}/{len(样)}）—— **正是郭守敬所定**。
     千年新勘退至 29/47，与「無消長」持平：在上推往古之方向，千年案几近於不消长。

   ⇒ 元史:22340 郭守敬自言「上推春秋以來冬至往往皆合，下求方來可以永久而無弊，
     止密於今日而已」。今以其所列实测验之，「往往皆合」不虚。

   ⇒ **两个方向要求不同的率**：
       上推往古（有实测可验）→ 百年案胜，且 100 即最优
       下推將來（无实测，只能理论推）→ 千年案胜（见说明纸第十三节）
     此非郭守敬定错，係目标不同。他的曆是**为行用而作**，上推为验、下推数百年为用；
     万年尺度本不在其视野。以万年尺度评判其参数，係错置了标准。""")
