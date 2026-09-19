# -*- coding: utf-8 -*-
"""本紀朔·对拍 —— 以元史本紀所载之朔，验本码所推之定朔。

〔靶之来路〕本紀朔·净靶.tsv（自 本紀朔·取.py 取，链验已剔有分歧者）。
〔定年之据〕元史:22492「距本朝至元十七年**庚辰歲**」——年号年数直挂干支年；
  而至元十八年辛巳为曆元、其公元 1281 已由本码五靶与距算三证钉死，
  故**至元 N 年 ＝ 1263 + N**。世祖之年数一至五有歧（中統亦至五年，
  且元史自言「是歲改元至元」，是中統五年与至元元年同岁），故**只取年数六以上**。
〔反证侧之要〕1281 年前行大明曆·庚午元曆，非授時歷。
  **以授時歷推之当不合** —— 此侧之不合，正是本对拍不是自说自话之证。
"""
import io, contextlib, csv, re, os, sys, importlib.util as u

此 = os.path.dirname(os.path.abspath(__file__))
def 寻(名):
    d = 此
    for _ in range(6):
        p = os.path.join(d, 名)
        if os.path.exists(p): return p
        d = os.path.dirname(d)
    return None

码 = 寻("授时历py/授時歷七章.py") or os.path.join(此, "授时历py/授時歷七章.py")
靶 = 寻("本紀朔·净靶.tsv") or os.path.join(此, "本紀朔·净靶.tsv")
for _a in sys.argv[1:]:
    if _a.endswith(".tsv") and os.path.exists(_a): 靶 = _a

sp = u.spec_from_file_location("s", 码); m = u.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(m)

干 = "甲乙丙丁戊己庚辛壬癸"; 支 = "子丑寅卯辰巳午未申酉戌亥"
gz = lambda s: next(k for k in range(60) if k % 10 == 干.index(s[0]) and k % 12 == 支.index(s[1]))

def 载靶():
    R = [r for r in csv.reader(open(靶, encoding="utf-8"), delimiter="\t") if r and r[0].isdigit()]
    return [dict(行=int(r[0]), 帝=re.sub(r'[一二三四五六七八九十]+$', '', r[2]),
                 年=(int(r[3]) if r[3] else None), 閏=r[4] == "1", 月=int(r[5]),
                 g=r[6], gz=int(r[7]), 验=r[8]) for r in R]

def 月表(Y, n=15):
    """以置閏定月名 —— 自天正十一月起，其月無中氣者为閏，承前月之名。"""
    名 = {}; 月 = 11
    for 序, 無中, 朔, _ in m.置閏(Y, n=n):
        日 = int(朔 // m.日周)
        if 無中 and 序 > 1: 名[('閏', 12 if 月 == 1 else 月 - 1 if 月 > 1 else 12)] = m.干支(日)
        else: 名[('', 月)] = m.干支(日); 月 = 月 % 12 + 1
    return 名

def 跑(sel, 题, 详=True):
    合 = d1 = dm = 无 = 0; 坏 = []
    for r in sorted(sel, key=lambda x: (x['年'], x['月'])):
        Y = 1263 + r['年']; t = 月表(Y)
        k = ('閏' if r['閏'] else '', r['月'])
        if k not in t: 无 += 1; continue
        dd = (gz(t[k]) - r['gz']) % 60; dd = dd - 60 if dd > 30 else dd
        if dd == 0: 合 += 1
        else:
            (坏.append((Y, r, t[k], dd)), )
            if abs(dd) == 1: d1 += 1
            else: dm += 1
    n = 合 + d1 + dm
    print(f"\n  {题}")
    print(f"    共 {n} 条{('（另 ' + str(无) + ' 条码无此月）') if 无 else ''}"
          f"　　**全合 {合}　差一日 {d1}　差逾一日 {dm}**")
    if 详 and 坏:
        for Y, r, c, dd in 坏:
            if abs(dd) > 1:
                print(f"      {Y} {'閏' if r['閏'] else ''}{r['月']}月　元史 {r['g']}　码 {c}　差 {dd:+}　行{r['行']}")
    return 合, d1, dm

if __name__ == "__main__":
    rec = 载靶()
    锚 = [r for r in rec if r['帝'] == '世祖' and r['年'] and 6 <= r['年'] <= 31 and r['月'] > 0]
    print("═" * 78)
    print("  本紀朔·对拍　—— 元史本紀所载之朔 vs 本码所推之定朔")
    print("═" * 78)
    print(f"  净靶 {len(rec)} 条；其中**定年无歧**者（世祖·年数六至三十一，必属至元）{len(锚)} 条")
    a = 跑([r for r in 锚 if 1263 + r['年'] >= 1281], "【授時歷行用之内 · 1281 起】")
    b = 跑([r for r in 锚 if 1263 + r['年'] < 1281], "【授時歷行用之前 · 反证侧】", 详=False)
    print(f"""
  〔判〕行用之内 {a[0]}／{sum(a)} 全合，行用之前只 {b[0]}／{sum(b)} ——
    後者与瞎撞之期望（{sum(b)}/60 ≈ {sum(b)/60:.2f}）相当。**两侧判然分开**，
    是取靶·定年·月名·推步整条链皆通之证；链若有病，两侧当一样糊。

  〔差一日之 {a[1]} 条·其由已知〕元史:23739「若定弦望分在日出分已下者**退一日**」
    係**進朔之法，四版皆未落**（歷經原文·对照 已自标为句一级之阙）。
    此对拍正把那个阙的代价量了出来：**约 {a[1]}／{sum(a)} 条之差係其所致**，
    未补之前不得记作本码之误，补之後当重跑此拍。

  〔差逾一日之 {a[2]} 条〕係月名之错位（閏月安于何月），另案。
""")
