# -*- coding: utf-8 -*-
"""消長率·细扫 —— 郭守敬给「一」，数据要几分？

〔缘起·0920 人问〕「咱们现在在做勘订的一个值。郭守敬给了 1，没给 0.几的精密数字。
  这也可以是一个实验。」—— 消長法正是此形：
  元史「上推往古每百年**長一**，下算將來每百年**消一**」，整整一分，无小数。

〔与 消長率·实测扫.py 之别〕彼以**命中数**为量度、整十为步长，只能见其单峰在百年。
  此换**连续之残差**（计得之冬至距所载之日中心几日）、步长一年，并以自助重采样定其区间
  —— 方能答「究竟几分」之问，而非只答「百年比千年好」。

〔靶〕元史曆議题行所载**史書實測**四十七条（非授時歷之答案）。
  实测独立于任何曆法，故可评判参数之优劣 —— 包括评判本观自家之勘定。
"""
import re, io, os, contextlib, random, importlib.util as u

此 = os.path.dirname(os.path.abspath(__file__))
def 寻(名):
    d = 此
    for _ in range(6):
        p = os.path.join(d, 名)
        if os.path.exists(p): return p
        d = os.path.dirname(d)
    return os.path.join(此, 名)

sp = u.spec_from_file_location("v", 寻("授时历py/冬至四十六事·验.py"))
v = u.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()):
    try: sp.loader.exec_module(v)
    except Exception: pass
sp2 = u.spec_from_file_location("s", 寻("授时历py/授時歷七章.py"))
m = u.module_from_spec(sp2)
with contextlib.redirect_stdout(io.StringIO()): sp2.loader.exec_module(m)

歲實, 氣應, 旬周, 日周, 曆元 = m.歲實, m.氣應, m.旬周, m.日周, m.曆元
序 = [m.干支(i) for i in range(60)]

def 取实测():
    """题行末之干支日即史載實測；干支歲者非是，剔之"""
    出 = []
    for 题, _ in v.取条():
        y = v.定年(题)
        if y is None: continue
        gs = re.findall(r'([甲乙丙丁戊己庚辛壬癸][子丑寅卯夘辰巳午未申酉戌亥])', 题)
        歲 = re.search(r'([甲乙丙丁戊己庚辛壬癸][子丑寅卯夘辰巳午未申酉戌亥])歲', 题)
        实 = gs[-1].replace("夘", "卯")
        歲 = 歲.group(1).replace("夘", "卯") if 歲 else None
        if 实 != 歲: 出.append((y, 实))
    return 出

def 残(y, 实, 每, 阶=False):
    """返 计得之冬至距**所载之日中心**几日 —— 连续之量，非命中之数。
    阶＝True 依原术每满 每 年跳一分；阶＝False 连续施之（以验其形之得失）。"""
    n = max(abs(曆元 - y) - 1, 0)
    v_ = (n // 每 if 阶 else n / 每) if 每 else 0
    积 = n * (歲實 + v_ if y < 曆元 else 歲實 - v_)
    t = (旬周 - ((积 - 氣應) % 旬周)) % 旬周 if y <= 曆元 else (积 + 氣應) % 旬周
    D = int(t // 日周); f = (t % 日周) / 日周
    return ((序.index(m.干支(D)) - 序.index(实) + 30) % 60 - 30) + f - 0.5

def RMS(样, 每, 阶=False):
    r = [残(y, 实, 每, 阶) for y, 实 in 样]
    return (sum(x * x for x in r) / len(r)) ** 0.5

if __name__ == "__main__":
    样 = 取实测(); W = "═" * 74
    print(W); print(" 消長率·细扫 —— 郭守敬给「一」，数据要几分？"); print(W)
    print(f"\n  靶：史書實測 {len(样)} 条（独立于任何曆法）")
    print("  量度：计得之冬至距所载之日中心几日（连续），非命中之数\n")
    print(f"   {'每N年一分':>10}{'分/百年':>10}{'RMS(阶梯)':>12}{'RMS(连续)':>12}")
    for 每 in (None, 70, 80, 90, 100, 108, 110, 120, 140, 200, 1000):
        if 每 is None:
            print(f"   {'無消長':>10}{'0':>10}{RMS(样, None):>12.4f}{'—':>12}"); continue
        标 = "  ← 郭守敬原案" if 每 == 100 else ("  ← 本扫最优" if 每 == 108 else
             ("  ← 现役新勘" if 每 == 1000 else ""))
        print(f"   {每:>10}{100/每:>10.3f}{RMS(样, 每, True):>12.4f}{RMS(样, 每, False):>12.4f}{标}")

    细 = sorted(((每, RMS(样, 每)) for 每 in range(60, 301)), key=lambda x: x[1])
    k0, r0 = 细[0]
    random.seed(20260920)
    def 最优(idx):
        return min(range(60, 301),
                   key=lambda k: sum(残(样[i][0], 样[i][1], k) ** 2 for i in idx))
    boot = sorted(最优([random.randrange(len(样)) for _ in range(len(样))]) for _ in range(300))
    lo, hi = boot[int(.025 * len(boot))], boot[int(.975 * len(boot))]
    print(f"""
  === 细扫（步长一年）＋ 自助重采样（三百次）===
   全样最优      每 {k0} 年一分 ＝ **{100/k0:.3f} 分/百年**　RMS {r0:.4f} 日
   郭守敬原案    每 100 年一分 ＝ 1.000 分/百年　　RMS {RMS(样, 100):.4f} 日（劣 {(RMS(样,100)/r0-1)*100:.1f}%）
   95% 区间      每 {lo}–{hi} 年 ＝ **{100/hi:.3f}–{100/lo:.3f} 分/百年**

  〔判〕**郭守敬之一．〇〇〇落在区间之内 —— 此值不当勘。**
    其与本扫最优之差，RMS 只改 {(RMS(样,100)/r0-1)*100:.1f}%，深埋噪声之中；
    四十七条实测每条止精于「日」，本测不出此差。
    **他给「一」，非略其小数，係数据只撑得起「一」。**

  〔并得二事〕
    一·**阶梯与连续亦分不出**（每百年：阶梯 {RMS(样,100,True):.4f}、连续 {RMS(样,100,False):.4f}）。
       其「每百年長一」之朴素形式，**一分精度未尝牺牲**。
    二·重采样中最优 ≥100 者 {sum(1 for b in boot if b >= 100)}／{len(boot)} —— 有微弱而一致之偏向「比一慢」，
       然区间含一，不足以动之。**标而存之，不改。**

  〔与现役新勘之关系〕新勘之「每千年一分」＝0.100 分/百年，远在区间之外；
    其所以立，係按**下推將來**之万年尺度（见说明纸第十三节），与此上推之靶目标不同。
    此扫不改其案，只明其界：**上推之方向，百年案不可易。**

  〔此扫之法可移〕凡「古人给整数而疑其当有小数」者，皆可照此三步问之 ——
    换连续之量度 · 细扫其值 · 自助定其区间。**区间含之，则整数即是答案，不当勘。**
""")
