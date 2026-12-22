# 五星外证 —— 定合（木火土之合、金水之上合）之时，对今之行星轨道。离线可跑，不取外物
# 尺：JPL「Approximate Positions of the Planets」表 2a／2b（公元前 3000 至公元 3000 年之平根数，https://ssd.jpl.nasa.gov/planets/approx_pos.html）
#     此係近似根数，土木约十分之几度、余星百分之几度，验「日」之差足用，验「时」不足
# 用法：python3 五星外证.py > 五星外证回执.txt
import bisect, contextlib, importlib.util as u, io, math, os, sys
sys.dont_write_bytecode = True
此 = os.path.dirname(os.path.abspath(__file__)); 根 = os.path.dirname(os.path.dirname(此))
def 载(路):
    s = u.spec_from_file_location("历", 路); m = u.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
弧 = math.radians
# a e i L ϖ Ω ；每世纪之变
根数 = {
 "水": ((.38709843, .20563661, 7.00559432, 252.25166724, 77.45771895, 48.33961819), (0, .00002123, -.00590158, 149472.67486623, .15940013, -.12214182)),
 "金": ((.72332102, .00676399, 3.39777545, 181.97970850, 131.76755713, 76.67261496), (-.00000026, -.00005107, .00043494, 58517.81560260, .05679648, -.27274174)),
 "地": ((1.00000018, .01673163, -.00054346, 100.46691572, 102.93005885, -5.11260389), (-.00000003, -.00003661, -.01337178, 35999.37306329, .31795260, -.24123856)),
 "火": ((1.52371243, .09336511, 1.85181869, -4.56813164, -23.91744784, 49.71320984), (.00000097, .00009149, -.00724757, 19140.29934243, .45223625, -.26852431)),
 "木": ((5.20248019, .04853590, 1.29861416, 34.33479152, 14.27495244, 100.29282654), (-.00002864, .00018026, -.00322699, 3034.90371757, .18199196, .13024619)),
 "土": ((9.54149883, .05550825, 2.49424102, 50.07571329, 92.86136063, 113.63998702), (-.00003065, -.00032044, .00451969, 1222.11494724, .54179478, -.25015002))}
长差 = {"木": (-.00012452, .06064060, -.35635438, 38.35125), "土": (.00025899, -.13434469, .87320147, 38.35125)}
会合 = {"木": 398.884, "火": 779.936, "土": 378.092, "金": 583.921, "水": 115.8775}
def 位(星, 日):
    T = (日 - 2451545) / 36525
    a, e, i, L, w, O = [p + q * T for p, q in zip(*根数[星])]
    M = L - w
    if 星 in 长差: b, c, s, f = 长差[星]; M += b * T * T + c * math.cos(弧(f * T)) + s * math.sin(弧(f * T))
    M = 弧((M + 180) % 360 - 180); E = M
    for _ in range(20): E -= (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    x, y = a * (math.cos(E) - e), a * math.sqrt(1 - e * e) * math.sin(E)
    p, q, r = 弧(w - O), 弧(O), 弧(i)
    return ((math.cos(p) * math.cos(q) - math.sin(p) * math.sin(q) * math.cos(r)) * x - (math.sin(p) * math.cos(q) + math.cos(p) * math.sin(q) * math.cos(r)) * y,
            (math.cos(p) * math.sin(q) + math.sin(p) * math.cos(q) * math.cos(r)) * x + (math.cos(p) * math.cos(q) * math.cos(r) - math.sin(p) * math.sin(q)) * y)
def 离(星, 日):      # 地心视黃經：星 − 日；兼返星之远近
    e = 位("地", 日); p = 位(星, 日); 距 = math.hypot(p[0] - e[0], p[1] - e[1])
    p = 位(星, 日 - 距 * .0057755)
    return (math.degrees(math.atan2(p[1] - e[1], p[0] - e[0]) - math.atan2(-e[1], -e[0])) + 180) % 360 - 180, 距
def 诸合(星, 始, 终):
    远 = {"水": 1, "金": 1, "火": 2, "木": 3.5, "土": 8}[星]; 出 = []; t = 始; 前, _ = 离(星, t)
    while t < 终:
        今, 距 = 离(星, t + 2)
        if 前 * 今 <= 0 and abs(前) < 20 and abs(今) < 20 and 距 > 远:
            a, b = t, t + 2
            for _ in range(20):
                c = (a + b) / 2
                if 离(星, a)[0] * 离(星, c)[0] <= 0: b = c
                else: a = c
            出.append(a); t += 会合[星] * .6; 前, _ = 离(星, t); continue
        t += 2; 前 = 今
    return 出
def 冬至(年):        # 年末之冬至（JD）：日之视黃經至 270 度；岁差以平黃經计
    t = 1721057.5 + 年 * 365.2425 + 355
    for _ in range(8):
        e = 位("地", t); T = (t - 2451545) / 36525
        λ = math.degrees(math.atan2(-e[1], -e[0])) + 1.3969713 * T + .0003086 * T * T - .0057
        t -= ((λ - 270 + 180) % 360 - 180) / .9856
    return t
京 = 116.4 / 360
段们 = ((1, 300), (700, 1000), (1200, 1400), (1650, 1850), (1950, 2050))
def 差(历, 星, 段, 真):
    原合 = 历.平合; 出 = []
    try:
        for 年 in range(*段, 2):
            z = 冬至(年 - 1); 日, 分 = 历.天正冬至(年)
            基 = min((j for j in range(int(z) - 40, int(z) + 40) if (j + 49) % 60 == 日), key=lambda j: abs(j - z)) + 分 / 1e4
            for 次 in range(3 if 星 == "水" else 1):      # 水星一岁三合，皆取；只取首合则偏在春初
                def 推(x, y, k=次): b = 原合(x, y)[1] + k * 历.五星[x]["周率"]; return b / 1e4, b
                历.平合 = 推
                t = 基 + 历.定合定積定星(星, 年)["定積"] - 京 - .5
                k = bisect.bisect(真, t); 出.append(t - min(真[max(0, k - 1):k + 1], key=lambda v: abs(v - t)))
    finally: 历.平合 = 原合
    return 出
if __name__ == "__main__":
    原, 今 = 载(os.path.join(根, "授时历py/授時歷七章.py")), 载(os.path.join(根, "授时历今修/py/授時歷今修.py"))
    print("五星定合外证（推算 − 今之轨道；单位：日；均 / 均方根 / 最大）\n")
    for 星 in "木火土金水":
        真 = 诸合(星, 1721000.0, 2470500.0)
        for a, b in 段们:
            行 = []
            for 名, 历 in (("原文", 原), ("今修", 今)):
                d = 差(历, 星, (a, b), 真)
                行.append(f"{名} {sum(d)/len(d):+6.2f} / {(sum(x*x for x in d)/len(d))**.5:5.2f} / {max(map(abs, d)):5.2f}")
            print(f"{星}  {a:>4}–{b:<4}　" + "　｜　".join(行))
        print()
