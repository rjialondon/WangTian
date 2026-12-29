"""外证 · 圭影。以郭守敬至元间大都四丈表实测影长，考朱载堉步晷之法与今日天文算法。

今法：Meeus 低精度日躔，加蒙气差，取北京北纬 39.905 度、东经 116.4 度。景符取日心，故不计日半径。
用法：python3 -B 外证·圭影.py    无须联网。
"""
from math import asin, degrees, radians, sin, tan
from pathlib import Path

from 晷漏 import 午影, 度

根 = Path(__file__).resolve().parent
癸卯 = 2187830                                           # 1277 年 12 月 14 日儒略日，至元十四年冬至所在日


def 今影(儒略日, 纬=39.905):
    日 = 儒略日 - 2451545
    纪 = 日 / 36525
    平 = radians(357.52911 + 35999.05029 * 纪 - 0.0001537 * 纪**2)
    中 = (1.914602 - 0.004817 * 纪) * sin(平) + (0.019993 - 0.000101 * 纪) * sin(2 * 平) + 0.000289 * sin(3 * 平)
    黄经 = 280.46646 + 36000.76983 * 纪 + 0.0003032 * 纪**2 + 中 - 0.00569
    距 = 23.4392911 - 0.0130042 * 纪 - 1.64e-7 * 纪**2 + 5.04e-7 * 纪**3
    高 = 90 - 纬 + degrees(asin(sin(radians(距)) * sin(radians(黄经))))
    高 += 1.02 / 60 / tan(radians(高 + 10.3 / (高 + 5.11)))
    return 40 / tan(radians(高))


行 = [l.split("\t") for l in (根 / "圭影实测.tsv").read_text(encoding="utf-8").splitlines()[2:]]
首 = {1276: -365, 1277: 0, 1278: 365}                    # 各年冬至所在日去癸卯日数：戊戌、癸卯、戊申
if __name__ == "__main__":
    print("史书年月日\t辰\t郭守敬实测\t今法\t今减郭\t朱法\t朱减郭\t记")
    齐 = {"冬": [], "余": []}
    朱差 = {"冬": [], "余": []}
    for 年, 日, 月日, 辰, 影, *余 in 行:
        年, 日, 影 = int(年), int(日), float(影)
        今 = 今影(癸卯 + 首[年] + 日 - 116.4 / 360)
        朱 = float(午影(年, 日, 表=40))
        校 = float(余[0]) if 余 and 余[0] else None
        print(月日, 辰, f"{影:.4f}", f"{今:.3f}", f"{今 - 影:+.3f}", f"{朱:.3f}", f"{朱 - 影:+.3f}", f"校作 {校:.4f}，今减校 {今 - 校:+.3f}" if 校 else "疑有误字" if 余 else "", sep="\t")
        if 余 and not 校:
            continue
        季 = "冬" if 影 > 70 else "余"
        齐[季].append(今 - (校 or 影))
        朱差[季].append((朱 / (校 or 影) - 1) * 100)
    for 季, 名 in (("冬", "影长七丈以上"), ("余", "其余")):
        v = 齐[季]
        均 = sum(v) / len(v)
        print(f"{名} {len(v)} 条：今减郭均 {均:+.3f} 尺，离均最大 {max(abs(x - 均) for x in v):.3f} 尺；朱法偏长 {min(朱差[季]):.2f}% 至 {max(朱差[季]):.2f}%")
    条 = [(int(y), int(d), float(r[0]) if r and r[0] else float(s)) for y, d, _, _, s, *r in 行 if not (r and not r[0])]
    for φ in ("40.75", "40.65", "40.55", "40.45"):
        差 = [float(午影(y, d, 度(φ), 40)) - s for y, d, s in 条]
        print(f"北极出地取 {φ} 古度（{float(φ) * 360 / 365.25:.2f} 度），朱法绝对均差 {sum(map(abs, 差)) / len(差):.3f} 尺，最大 {max(map(abs, 差)):.3f} 尺")
