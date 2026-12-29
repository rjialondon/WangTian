"""外证：以今天的天文算法考明修之月离、交道、五星。无须联网。今天之天见 今天.py。

用法：python3 -B 外证·月星.py > 外证·月星·回执.txt
"""
import sys

from 今天 import atan2, cos, degrees, radians, sin
from 今天 import 世纪, 冬至度, 差度, 日经, 星经纬, 月经纬, 赤纬
from 日躔 import 每日夜半, 周應, 躔中, 躔周
from 月离 import 临午, 去极, 朔望, 正交, 每日
from 五星 import 合應, 平合, 定合, 定见伏, 段目, 诸段, 逐日

法 = 周應["明修·万年"][0]


def 记(题, 列, 位=2):
    列 = [float(x) for x in 列]
    均 = sum(列) / len(列)
    print(题, len(列), *(f"{x:.{位}f}" for x in (均, (sum(x * x for x in 列) / len(列))**0.5, max(map(abs, 列)))), sep="\t")


def 中(列):
    return sum(列) / len(列)


def 散(列):
    均 = 中(列)
    return (sum((x - 均)**2 for x in 列) / len(列))**0.5


def 逼(式, 左, 右):
    for _ in range(50):
        半 = (左 + 右) / 2
        if (式(左) > 0) == (式(半) > 0):
            左 = 半
        else:
            右 = 半
    return 左


def 真合(星, 近, 宽):
    """近某积日之合日：星与日黄经同。"""
    差 = lambda t: 差度(冬至度(星经纬(星, 世纪(t))[0]), 冬至度(日经(世纪(t))))
    候 = [k for k in range(-宽, 宽) if 差(近 + k) * 差(近 + k + 1) <= 0 and abs(差(近 + k)) < 10]
    if not 候:
        return None
    k = min(候, key=abs)
    return 逼(差, 近 + k, 近 + k + 1)


def 验天():
    """先验尺子：已知天象之力学时儒略日。"""
    print("一 · 先验今天之天。已知天象，差若干日")
    黄差 = lambda 星, 偏: lambda jd: (星经纬(星, (jd - 2451545) / 36525)[0] - 日经((jd - 2451545) / 36525) - 偏 + 180) % 360 - 180
    for 名, 星, jd, 偏 in (("水星凌日 2019-11-11", "水", 2458799.139, 0), ("水星凌日 2006-11-08", "水", 2454048.404, 0),
                         ("金星凌日 2012-06-06", "金", 2456084.562, 0), ("火星冲 2003-08-28", "火", 2452880.25, 180)):
        差 = 逼(黄差(星, 偏), jd - 3, jd + 3) - jd
        print(名, f"{差:+.3f}", sep="\t")


def 考月():
    print("\n二 · 月与日，冬至年 1560 至 1616，每四年取四月。古度\n项\t例\t平均\t均方根\t最大")
    加时, 夜, 极, 交纬, 交度, 午 = [], [], [], [], [], {"昏": [], "夜半": [], "晨": []}
    for y in range(1560, 1620, 4):
        冬至 = 法(y)
        for m in range(0, 12, 3):
            for 望 in (False, True):
                t, g, _ = 朔望(y, m, 望)
                加时.append(差度(float(g % 躔周), 冬至度(月经纬(世纪(冬至 + t))[0])))
            时, 交积 = 正交(y, m)
            经, 纬 = 月经纬(世纪(冬至 + 时))
            交纬.append(纬)
            交度.append(差度(float(交积), 冬至度(经)))
            望日 = int(冬至 % 1 + 朔望(y, m, True)[0])
            for 日, 项 in 每日(y, m).items():
                T = 世纪(冬至 // 1 + 日)
                经, 纬 = 月经纬(T)
                夜.append(差度(float(项[0]), 冬至度(经)))
                极.append((float(去极(项[0], 交积)) * 360 / 365.25 - 90 + 赤纬(经, 纬, T)) * 365.25 / 360)
                if 项[1] is None:
                    continue
                视 = "昏" if 日 < 望日 - 3 else "晨" if 日 > 望日 + 3 else "夜半"
                T = 世纪(冬至 // 1 + 日 + 临午(y, 日, 项, 视)[2])
                经, 纬 = 月经纬(T)
                l, b, ε = radians(经), radians(纬), radians(23.4392911 - 0.0130042 * T)
                赤经 = degrees(atan2(sin(l) * cos(ε) - sin(b) / cos(b) * sin(ε), cos(l)))
                世 = T * 36525 - 120 / 86400
                午[视].append(((280.46061837 + 360.98564736629 * 世 + 0.000387933 * T * T + 116.4 - 赤经 + 180) % 360 - 180) * 4)
    日 = [差度(float(度), 冬至度(日经(世纪(法(y) // 1 + k)))) for y in range(1560, 1610, 10) for k, (度, _) in 每日夜半(y).items()]
    记("每日晨前夜半黄道日度", 日)
    记("定朔望加时月度", 加时)
    记("每日晨前夜半月度", 夜)
    记("每日月去极度", 极)
    记("正交时月纬（今度）", 交纬)
    记("正交月度", 交度)
    for 视, 列 in 午.items():
        记(f"月临午位，视{视}（分钟）", 列, 1)


def 考星():
    print("\n三 · 五星诸段定积度较今天，冬至年 1500 至 1647，每七年。古度\n星\t例\t平均\t均方根\t最大")
    for 星 in "土木火金水":
        for 新 in (False, True) if 星 == "火" else (False,):
            for 历 in 合應:
                式 = 周應[历][0]
                记(f"{星}{'·夹注新改' if 新 else ''}·{历[-2:]}", [差度(float(度), 冬至度(星经纬(星, 世纪(式(y) + 日, 式))[0]))
                    for y in range(1500, 1650, 7) for _, 日, 度, _ in 诸段(y, 星, 历, 新)[:-1]])
    print("\n每日晨前夜半星度，冬至年 1550 至 1646，每六年一周，三日取一")
    for 星 in "土木火金水":
        差 = []
        for y in range(1550, 1650, 6):
            表 = 逐日(y, 星)
            差 += [差度(float(表[k]), 冬至度(星经纬(星, 世纪(法(y) // 1 + k))[0])) for k in sorted(表)[::3]]
        记(星, 差)
    print("\n四 · 合日，书推减今天，单位日。各纪前后二十年，隔年取一\n星\t纪\t例\t平合平均\t平合离散\t定合平均\t定合离散\t退定合平均\t退定合离散")
    for 星 in "土木火金水":
        for 纪 in (1280, 1600):
            平, 定, 退 = [], [], []
            for y in range(纪 - 20, 纪 + 21, 2):
                冬至 = float(法(y))
                近 = 冬至 + float(诸段(y, 星)[0][1])
                真 = 真合(星, 近, 30)
                if 真:
                    平.append(近 - 真)
                    定.append(冬至 + float(定合(y, 星)[0]) - 真)
                if 星 in "金水":
                    位 = next(i for i, 段 in enumerate(段目[星]) if 段[0] == "合退伏")
                    真 = 真合(星, 冬至 + float(诸段(y, 星)[位][1]), 14)
                    if 真:
                        退.append(冬至 + float(定合(y, 星, 退合=True)[0]) - 真)
            print(星, 纪, len(平), *(f"{f(列):.2f}" if 列 else "" for 列 in (平, 定, 退) for f in (中, 散)), sep="\t")
    print("\n五 · 见伏时星距日，今天所算黄道古度，冬至年 1550 至 1646。书定伏见度：土 18 木 13 火 19 金 10.5 水 16.5 与 19\n星\t见伏\t平均\t离散")
    for 星 in "土木火金水":
        for 见, 晨 in ((True, True), (False, False)) if 星 in "土木火" else ((True, False), (False, False), (True, True), (False, True)):
            距 = []
            for y in range(1550, 1650, 6):
                T = 世纪(法(y) + 定见伏(y, 星, 见, 晨))
                距.append(abs(差度(冬至度(星经纬(星, T)[0]), 冬至度(日经(T)))))
            print(星, ("晨" if 晨 else "夕") + ("见" if 见 else "伏"), f"{中(距):.1f}", f"{散(距):.1f}", sep="\t")


def 考火():
    print("\n六 · 火星「縮初盈末」之率，正文与夹注新改相较。诸段定积度减今天，按入历所在分组")
    print("段\t入历\t例\t正文平均\t新改平均\t正文均方根\t新改均方根")
    for 段名 in ("合伏", "夕退"):
        组 = {"盈末 61–183": [[], []], "縮初 183–304": [[], []]}
        位 = next(i for i, 段 in enumerate(段目["火"]) if 段[0] == 段名)
        for y in range(1500, 1660):
            入 = (平合(y, "火")[1] + sum(段[3] for 段 in 段目["火"][:位])) % 躔周
            名 = "盈末 61–183" if 躔周 / 6 <= 入 < 躔中 else "縮初 183–304" if 躔中 <= 入 < 躔周 * 5 / 6 else None
            if 名:
                for k in (0, 1):
                    _, 日, 度, _ = 诸段(y, "火", 新火=bool(k))[位]
                    组[名][k].append(差度(float(度), 冬至度(星经纬("火", 世纪(法(y) + 日))[0])))
        for 名, 列 in 组.items():
            print(段名, 名, len(列[0]), *(f"{中(x):+.2f}" for x in 列), *(f"{(sum(e * e for e in x) / len(x))**0.5:.2f}" for x in 列), sep="\t")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    验天()
    考月()
    考星()
    考火()
