"""郭朱同台：授时历（元版）与明修（万年）各推月食，以 NASA 月食表为尺。

用法：python3 -B 外证·郭朱同台.py [--数据 目录] > 外证·郭朱同台·回执.txt
数据不随仓，首跑自取 https://eclipse.gsfc.nasa.gov/LEcat5/ ，存于 --数据 所指目录（默认系统临时目录）。
NASA 之力学时减其表所列 ΔT 得世界时，加大都经度（116.4°E）与时差（均时差）得当地视时，再与二家食甚相较。
只取本影月食。日食须论观者所在，不入此件。
"""
import contextlib, io, math, re, statistics, sys, tempfile, urllib.request
from pathlib import Path

根 = Path(__file__).resolve().parent
sys.path[:0] = [str(根), str(根.parent / "授时历py")]
with contextlib.redirect_stdout(io.StringIO()):
    import 授時歷七章 as 郭
from 交食 import 交食

据 = Path(sys.argv[sys.argv.index("--数据") + 1] if "--数据" in sys.argv else Path(tempfile.gettempdir()) / "授时历明修·外证数据")
段列 = ("0201-0300", "0401-0500", "1201-1300", "1301-1400", "1401-1500", "1501-1600", "1601-1700")
月名 = {名: i + 1 for i, 名 in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
经度 = 116.4 / 360
甲子差 = 49                                # 干支序 ＝（日号 ＋ 49）mod 60
旧轉定 = {14.4029: 14.4290, 12.1496: 12.0466, 12.8062: 12.8620, 14.3046: 14.3460}   # 二〇二六年十二月改正者：今 → 旧


def 日号(年, 月, 日):
    甲 = (14 - 月) // 12
    岁, 序 = 年 + 4800 - 甲, 月 + 12 * 甲 - 3
    号 = 日 + (153 * 序 + 2) // 5 + 365 * 岁 + 岁 // 4
    return 号 - 32083 if (年, 月, 日) < (1582, 10, 15) else 号 - 岁 // 100 + 岁 // 400 - 32045


def 均时差(号):
    """视时减平时，以日计。Meeus 低精度式，误差数秒。"""
    纪 = (号 - 2451545) / 36525
    黄经, 近点 = math.radians(280.46646 + 36000.76983 * 纪), math.radians(357.52911 + 35999.05029 * 纪)
    心, 斜 = 0.016708634 - 4.2037e-5 * 纪, math.tan(math.radians(23.4393 - 0.0130042 * 纪) / 2) ** 2
    return (斜 * math.sin(2 * 黄经) - 2 * 心 * math.sin(近点) + 4 * 心 * 斜 * math.sin(近点) * math.cos(2 * 黄经)
            - 斜 * 斜 / 2 * math.sin(4 * 黄经) - 1.25 * 心 * 心 * math.sin(2 * 近点)) / (2 * math.pi)


def 天(段):
    """返 [(食甚, 食分, 初亏至复圆之分钟)]。食分以月径十分计。"""
    件 = 据 / f"LE{段}.html"
    if not 件.exists():
        据.mkdir(parents=True, exist_ok=True)
        件.write_bytes(urllib.request.urlopen(f"https://eclipse.gsfc.nasa.gov/LEcat5/{件.name}", timeout=60).read())
    列, 年集 = [], set()
    for 行 in re.sub(r"<[^>]*>", "", 件.read_text(encoding="latin-1")).splitlines():
        m = re.match(r"\s*\d{5}\s+(-?\d+)\s+(\w{3})\s+(\d\d)\s+(\d\d):(\d\d):(\d\d)\s+(-?\d+)\s+-?\d+\s+\d+\s+(\S+)\s+\S+\s+-?\d+\.\d+\s+\d+\.\d+\s+(-?\d+\.\d+)\s+\d+\.\d+\s+(\S+)", 行)
        if m:
            年集.add(int(m[1]))
            if m[8][0] in "PT":
                平 = 日号(int(m[1]), 月名[m[2]], int(m[3])) + (int(m[4]) * 3600 + int(m[5]) * 60 + int(m[6]) - int(m[7])) / 86400 + 经度
                列.append((平 + 均时差(平), float(m[9]) * 10, float(m[10])))
    首, 末 = map(int, 段.split("-"))
    if 年集 != set(range(首, 末 + 1)):
        sys.exit(f"月食表 {段} 不全，请删 {件} 再取")
    return 列


def 二家(首, 末):
    """各返 [(食甚, 食分, 历时分钟, 行度)]。二家只出干支日，由岁月近似定其所在之六十日周。"""
    郭列, 朱列 = {}, {}
    for 年 in range(首 - 2, 末 + 1):               # 冬至年
        月食 = {r["月"] - 1: r for r in 郭.交食(年 + 1, 14) if r["望"]}
        for k in range(14):
            近 = 2188925 + (年 - 1280) * 365.2425 + k * 29.53     # 冬至在天正月内，月望距此不过半月
            def 定日(序):
                return round((近 - (序 - 甲子差)) / 60) * 60 + 序 - 甲子差
            r = 月食[k]
            if r["食分"] > 0:
                甚 = 定日(r["日"]) + r["甚分"] / 10000
                郭列[round(甚, 3)] = (甚, r["食分"], 2 * r["定用"] * 0.144, r["行度"])
            r = 交食(年, k, True)
            if r:
                甚 = 定日(int(r["食甚"] // 1) % 60) + float(r["食甚"] % 1)
                朱列[round(甚, 3)] = (甚, float(r["食分"]), float(r["復圓"] - r["初虧"]) * 1440, None)
    return 郭列.values(), 朱列.values()


均 = statistics.mean
print("郭朱同台：月食，以 NASA 月食表为尺。时刻取大都视时，差数单位为分钟，正为后天\n")
print("年代\t天\t家\t中\t漏\t虚报\t虚报最大食分\t食甚均差\t食甚绝对均差\t食甚最大差\t历时绝对均差")
总, 对, 改 = {"郭": [], "朱": []}, 0, []
for 段 in 段列:
    首, 末 = map(int, 段.split("-"))
    真 = 天(段)
    起, 止 = 日号(首, 1, 1), 日号(末 + 1, 1, 1)
    配 = {}
    for 家, 列 in zip(("郭", "朱"), 二家(首, 末)):
        中 = 配[家] = [min(列, key=lambda x: abs(x[0] - t)) for t, _, _ in 真]
        差 = [(x[0] - t) * 1440 for x, (t, _, _) in zip(中, 真)]
        得 = [abs(d) < 720 for d in 差]
        虚 = [x[1] for x in 列 if 起 <= x[0] < 止 and min(abs(x[0] - t) for t, _, _ in 真) >= 0.5]
        差 = [d for d, 有 in zip(差, 得) if 有]
        长 = [abs(x[2] - 时) for x, (_, _, 时), 有 in zip(中, 真, 得) if 有]
        总[家] += [(abs(d), l) for d, l in zip(差, 长)]
        print(段, len(真), 家, sum(得), len(真) - sum(得), len(虚), f"{max(虚, default=0):.2f}", f"{均(差):+.1f}", f"{均(map(abs, 差)):.1f}", f"{max(map(abs, 差)):.0f}", f"{均(长):.1f}", sep="\t")
    对 += sum(abs(a[0] - t) < abs(b[0] - t) for a, b, (t, _, _) in zip(配["郭"], 配["朱"], 真))
    改 += [(abs(x[2] - 时), abs(2 * 郭.定用分(x[1], 旧轉定[x[3]], True) * 0.144 - 时)) for x, (_, _, 时) in zip(配["郭"], 真) if x[3] in 旧轉定]
print()
for 家, 列 in 总.items():
    print(f"{家}：{len(列)} 食，食甚平均差 {均(d for d, _ in 列):.1f}，差不过一刻（14.4 分）者 {sum(d <= 14.4 for d, _ in 列)}，不过半时辰（60 分）者 {sum(d <= 60 for d, _ in 列)}；历时平均差 {均(l for _, l in 列):.1f}")
print(f"逐食相较，郭更近天者 {对}，余者朱更近")
print(f"\n轉定度四数改正所涉者 {len(改)} 食：历时平均差，旧 {均(b for _, b in 改):.2f}，今 {均(a for a, _ in 改):.2f}；今更近天者 {sum(a < b for a, b in 改)}")
