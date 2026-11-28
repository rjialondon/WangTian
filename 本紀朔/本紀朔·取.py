# -*- coding: utf-8 -*-
"""自藏经阁《元史·本紀》正文逐条取「某月干支朔」—— 不手打，不拟字。

出处：藏经阁/房/礼部/元史.md（正本，一字未改）

〔三层不相混〕照 歷經原文·取.py 之例：
  ① 本紀正文之朔记 —— 入 TSV，原句一字未改
  ② 志傳（卷四十八以下）—— 不取。其朔记别有来路（曆志之算例·天文志之食），非编年之实。
  ③ 卷末考證（四库馆臣点校层）—— 不取，另以 --校记 出之。
     〔此层非无用〕其校语正以《文献通考》校元史之朔与大小月，係现成之第三方校记，
     然**係後世之层，不得并入正文**，故另出。

〔何以只取本紀〕0919 人令「只用真靶」。本紀之朔係史官所记颁行之曆，
係授時歷行用之实；曆志之数係其自算，**自源不作证**。
"""
import re, sys, os

# 〔0919 之训〕本件须能居于两处 —— 望天支根之下，与 主枝 观星台/望天 之下（0.7施工 已于 0920 剪去），
#   二处距藏经阁之级数不同。若以固定级数写死，两支即分叉，而同改之时极易对拷而抹平
#   （0919 已栽一次：冬至四十六事·验.py 之观根被对拷抹平，赖「两支之异件数」之哨方觉）。
#   **故不写死级数，逐级上寻。** 一件两处皆活，无差可抹。
此 = os.path.dirname(os.path.abspath(__file__))
正本 = None
_d = 此
for _ in range(6):
    _p = os.path.join(_d, "藏经阁/房/礼部/元史.md")
    if os.path.exists(_p): 正本 = _p; break
    _d = os.path.dirname(_d)
for _a in sys.argv[1:]:                          # 亦可以首个非旗之参径指正本
    if not _a.startswith("--") and os.path.exists(_a): 正本 = _a; break
if 正本 is None:
    sys.exit("✗ 未得藏经阁之元史正本 —— 请以参指之")

卷标 = re.compile(r'^元史卷([一二三四五六七八九十百]+)$')
# 〔0919 四校·考證之标不止一形〕全书考證标一百八十六，而「元史卷N考證」只一百七十八；
#   余八皆作「**元史本紀卷N考證**」（卷八·九·十·十一·十二·十三·十四·十五），
#   **且正落本紀之内** —— 初版遂令八卷之考證漏入正文，其中「至元十九年…」「至元二十四年…」
#   之类回溯纪年更令年数倒退。**此病係链验查出**（同帝之内年由二十退作十九，链必不合）。
#   今放宽其形，凡「元史…考證」皆认。
考标 = re.compile(r'^元史\S*考證$')
紀标 = re.compile(r'^本紀(第[一二三四五六七八九十百]+)?$')
#   「閏月」有不系月数者（如卷五 1133 行「閏月庚午朔」），亦收，其月记 0 待考
#   〔0919 二校〕月名之集须含「一」—— 月不名「一月」而名「正月」，故初版漏之，
#     遂令「十一月」「十二月」皆断作「月」而月数为零（三十五条）。
朔记 = re.compile(r'(閏?)([正一二三四五六七八九十]{0,3})月([甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])朔')
# 〔0919 五校·大数粘连之坑，及六校之正〕元史无标点，赋税户口之数动辄
#   「…百九十六萬二千七百九十五」，其末字与下文之「十一年春正月」相接，
#   贪婪之匹配遂取「十五十一年」而解作五十一年（行2906 等四条即此）。
#   **五校曾以「前不得紧接数字」之负向回顾断之 —— 此法大误**：
#   卷十七之三年标（二十九年·四三十年·三十一年）皆前接数字，遂被尽杀，
#   年数停于旧值而不觉（其病反重于原病）。
#   **今改为取最长之合法后缀**：「十五十一」→「十一」，「四三十」→「三十」。
#   又元代无逾四十年之号（世祖至元三十一年为最），故年数须在一至四十之内。
年标 = re.compile(r'([元一二三四五六七八九十]{1,4})年(春|夏|秋|冬)?([正一二三四五六七八九十]{1,3})月')

# 〔0919 六校之二〕**只验其数之域不足，须验其形** —— 「四三十」之数得十而在域内，
#   遂被取作十年（实当作三十年）。故立成形之式：元／一–九／十［一–九］／［二–九］十［一–九］。
年之成形 = re.compile(r'^(元|[一二三四五六七八九]|十[一二三四五六七八九]?|[二三四五六七八九]十[一二三四五六七八九]?)$')

def 年之正(s):
    """自右取最长之**成形**后缀，返其数；无者返 None。"""
    for a in range(len(s)):
        t = s[a:]
        if 年之成形.match(t):
            v = 数(t)
            if 1 <= v <= 40: return v
    return None

# 〔夾注之判·留以防他处真有〕0919 四校後，正文中夾注实得 0 条 ——
#   前所见四条皆係漏网之卷末考證，非嵌于正文者。此判仍留为哨，不得以其为已见之事。
#   「按」字不可单认 —— 元有按察司·按察使，係常设之官。故以词族定界。
夾注起 = re.compile(r'(案|按)[\s\S]{0,24}?(原本|原刻|刻本|通考|本傳|舊本|干支訛)')
夾注止 = re.compile(r'(今改|改正|識之|而識|可考|從原文|之誤)')

def 夾注界(t):
    界 = []
    for m in 夾注起.finditer(t):
        e = 夾注止.search(t, m.end())
        界.append((m.start(), (e.end() if e and e.end() - m.start() < 120 else m.start() + 60)))
    界.sort(); 合 = []
    for a, b in 界:
        if 合 and a <= 合[-1][1]: 合[-1] = (合[-1][0], max(合[-1][1], b))
        else: 合.append((a, b))
    return 合


干 = "甲乙丙丁戊己庚辛壬癸"; 支 = "子丑寅卯辰巳午未申酉戌亥"
def 干支序(s):
    i, j = 干.index(s[0]), 支.index(s[1])
    return next(k for k in range(60) if k % 10 == i and k % 12 == j)

def 数(s):
    d = {'元':1,'一':1,'二':2,'三':3,'四':4,'五':5,'六':6,'七':7,'八':8,'九':9}
    if s == '十': return 10
    if '百' in s:
        a, b = s.split('百'); return d.get(a,1)*100 + (数(b) if b else 0)
    if '十' in s:
        if s.count('十') > 1: return 0          # 〔0919〕多「十」者非成数（大数粘连所致），返零
        a, b = s.split('十'); return (d.get(a,1) if a else 1)*10 + (d.get(b,0) if b else 0)
    return d.get(s, 0) if len(s) == 1 else 0

月数 = {'正':1,'二':2,'三':3,'四':4,'五':5,'六':6,'七':7,'八':8,'九':9,
        '十':10,'十一':11,'十二':12}

def 取():
    """〔0919 一校·硬折行之坑〕元史.md 係硬折行之本（每行约二十八字），
    **月名与干支每为行尾所断** —— 如卷二十「十一月己亥朔」之「十」在上行，
    按行匹配则误得「一月」，甚有整条被断而失者。初版即栽于此，十八条误、数条失。
    故须先**接正文为连续之文**，并存 offset→行号 之映，方可匹配。
    接者只接本紀正文；卷标·修官·紀标·帝名·考證皆不接，免其字混入。"""
    L = open(正本, encoding="utf-8").read().splitlines()
    卷 = 0; 在考 = False; 帝 = ""; 候帝 = False
    段 = []        # 每卷一段：(卷, 帝, 文, [每字之行号])
    文 = []; 映 = []
    def 收():
        if 文: 段.append((卷, 帝, "".join(文), list(映)))
        文.clear(); 映.clear()
    for ln, l in enumerate(L, 1):
        if 考标.match(l): 收(); 在考 = True; continue
        m = 卷标.match(l)
        if m:
            收(); 卷 = 数(m.group(1)); 在考 = False; continue
        if 紀标.match(l): 候帝 = True; continue
        if 候帝: 收(); 帝 = l.strip(); 候帝 = False; continue
        if 卷 == 0 or 卷 > 47 or 在考: continue
        if l.startswith("## 分卷") or "宋濂等修" in l or "宋濓等修" in l: continue
        文.append(l); 映.extend([ln] * len(l))
    收()

    出 = []; 夾 = []
    for 卷n, 帝n, t, mp in 段:
        界 = 夾注界(t)
        def 在夾注(o): return any(a <= o < b for a, b in 界)
        年 = None
        事 = []
        for ym in 年标.finditer(t):
            v = 年之正(ym.group(1))
            if v is not None: 事.append((ym.start(), "年", v))
        for mm in 朔记.finditer(t): 事.append((mm.start(), "朔", mm))
        事.sort(key=lambda x: x[0])
        for off, 类, v in 事:
            if 类 == "年": 年 = v; continue
            if 在夾注(off): 夾.append((mp[off], 卷n, v.group(0), t[max(0,off-16):off+18])); continue
            閏, 月, g = v.groups()
            出.append((mp[off], 卷n, 帝n, 年, 1 if 閏 else 0, 月数.get(月, 0),
                       g, 干支序(g), t[max(0, off-12):off+len(v.group(0))+12]))
    # 考證层另取（亦接行）
    校 = []
    卷 = 0; 在考 = False; buf = []; bl = []
    for ln, l in enumerate(L, 1):
        if 考标.match(l): 在考 = True; buf = []; bl = []; continue
        m = 卷标.match(l)
        if m:
            if 在考 and buf:
                t = "".join(buf)
                for mm in 朔记.finditer(t): 校.append((bl[mm.start()], 卷, mm.group(0), t[max(0,mm.start()-14):mm.start()+16]))
            卷 = 数(m.group(1)); 在考 = False; buf = []; bl = []; continue
        if 在考: buf.append(l); bl.extend([ln]*len(l))
    return 出, 校, 夾


# ═══ 链验 · 取靶之自校 ═══════════════════════════════════════════════════
# 〔其理〕同年之内相邻两朔，其干支之差必与月差相容 —— 每月非二十九日即三十日。
#   **此验不须先知公元年，亦不用本码之推步**，故不循环：它只以元史自身之内洽校元史。
# 〔其用〕先以此标出坏靶，然後方可以靶验码 ——
#   **否则元史抄错之处，必被当作本码之误而「修」之，是以讹改正。**
# 〔0919 初验〕四百三十六条中，同年相邻可验者三百一十对，相容三百零六，不相容四；
#   不相容者归于三条疑记（其一为二对所共）。三条之中二条係**一字之差**
#   （同干異支或同支異干），係抄刻之形。**疑而不改** —— 照阙疑三档，拟字不并入正文。

干支名 = lambda k: 干[k % 10] + 支[k % 12]

def 相容(d, k):
    """月差 k 之下，干支差 d 可容否（每月 29 或 30 日）"""
    return any(D % 60 == d for D in range(29 * k, 30 * k + 1))

def 净靶(出):
    """〔0919 人令「仅抄录无异议的数据，有分歧数据排除在外」〕
    **凡卷进不相容之对者，其两端皆排除** —— 错在哪一端，链本身判不了，不臆断。
    余者分二：**合**＝其所在之对皆相容（已受链之证）；**未验**＝无同年之邻可验，
    既未证亦未疑。**未验者不是分歧，仍收**，惟标其状，不冒充已证。"""
    _, _, 疑 = 链验(出)
    坏 = set()
    for a, b in zip(出, 出[1:]):
        if 帝归一(a[2]) != 帝归一(b[2]) or a[3] != b[3] or a[3] is None: continue
        k = b[5] - a[5]
        if k <= 0 or a[5] == 0 or b[5] == 0: continue
        d = (b[7] - a[7]) % 60
        if not (相容(d, k) or 相容(d, k + 1)): 坏.add(a[0]); 坏.add(b[0])
    受证 = set()
    for a, b in zip(出, 出[1:]):
        if 帝归一(a[2]) != 帝归一(b[2]) or a[3] != b[3] or a[3] is None: continue
        k = b[5] - a[5]
        if k <= 0 or a[5] == 0 or b[5] == 0: continue
        d = (b[7] - a[7]) % 60
        if 相容(d, k) or 相容(d, k + 1): 受证.add(a[0]); 受证.add(b[0])
    净 = [(r, ("合" if r[0] in 受证 else "未验")) for r in 出 if r[0] not in 坏]
    return 净, 坏


def 帝归一(h):
    """帝名带卷序（世祖一…世祖十四），同帝之相邻卷不可当作易帝。故去其尾之数。"""
    return re.sub(r'[一二三四五六七八九十]+$', '', h) or h


def 链验(出):
    """〔承疑之辨〕若所承之条自身已疑，则本条之不相容**或不在己**，
    係承前之疑而来，不得与独立之疑同论。故标之。"""
    合 = 异 = 0; 疑 = []; 已疑 = set()
    for a, b in zip(出, 出[1:]):
        if 帝归一(a[2]) != 帝归一(b[2]) or a[3] != b[3] or a[3] is None: continue
        k = b[5] - a[5]
        if k <= 0 or a[5] == 0 or b[5] == 0: continue               # 序乱或月未定者不验
        d = (b[7] - a[7]) % 60
        if 相容(d, k) or 相容(d, k + 1):                             # k+1 容一未标之閏
            合 += 1; continue
        异 += 1
        承疑 = a[0] in 已疑
        已疑.add(b[0])
        应 = sorted({(a[7] + D) % 60 for D in range(29 * k, 30 * k + 1)})
        近 = [干支名(c) for c in 应
              if 干支名(c)[0] == b[6][0] or 干支名(c)[1] == b[6][1]]
        疑.append((b[0], b[1], b[2], b[3], b[5], b[6],
                   "／".join(干支名(c) for c in 应),
                   "／".join(近) if 近 else "",
                   ("承疑" if 承疑 else "独疑"),
                   f"承 {a[5]}月{a[6]}（行{a[0]}）月差{k} 干支差{d}"))
    return 合, 异, 疑

if __name__ == "__main__":
    出, 校, 夾 = 取()
    if "--净" in sys.argv:
        净, 坏 = 净靶(出)
        合 = sum(1 for _, v in 净 if v == "合"); 未 = len(净) - 合
        print("#\t元史本紀正文之朔 · **净靶**（0919 人令：仅录无异议者）")
        print(f"#\t自 {len(出)} 条排除卷进不相容之对者 {len(坏)} 条，余 {len(净)} 条")
        print(f"#\t其中 链验受证 {合} 条 · 无同年之邻不可验 {未} 条（未验非分歧，仍录而标其状）")
        print("行\t卷\t帝\t年\t閏\t月\t干支\t干支序\t验\t原句")
        for r, v in 净:
            print("\t".join(("" if x is None else str(x)) for x in r[:8]) + f"\t{v}\t{r[8]}")
    elif "--疑" in sys.argv:
        合, 异, 疑 = 链验(出)
        print("#\t链验之疑 —— 同年相邻两朔干支差与月差不相容者")
        print(f"#\t可验 {合+异} 对：相容 {合} · 不相容 {异} · 归于 {len(疑)} 条疑记")
        print("#\t**疑而不改**：照阙疑三档，拟字不并入正文，只标其疑与应然之值")
        print("#\t独疑＝其疑在己；承疑＝所承之条已疑，本条之疑或不在己")
        print("行\t卷\t帝\t年\t月\t书作\t应然\t一字之差者\t疑之属\t所承")
        for r in 疑: print("\t".join(str(x) for x in r))
    elif "--夾注" in sys.argv:
        print("#\t元史本紀正文中之夾注所载之朔（後世点校层·不得并入正文）")
        print("行\t卷\t朔\t上下文")
        for r in 夾: print("\t".join(str(x) for x in r))
    elif "--校记" in sys.argv:
        print("#\t元史卷末考證所载之朔（後世点校层·不得并入正文）")
        print("行\t卷\t朔\t上下文")
        for r in 校: print("\t".join(str(x) for x in r))
    else:
        print("#\t元史本紀正文之朔\t自正本逐条取\t不手打不拟字")
        print("行\t卷\t帝\t年\t閏\t月\t干支\t干支序\t原句")
        for r in 出: print("\t".join("" if x is None else str(x) for x in r))
    _h, _y, _q = 链验(出)
    print(f"# 链验：可验 {_h+_y} 对 · 相容 {_h} · 不相容 {_y} · 疑记 {len(_q)} 条", file=sys.stderr)
    print(f"# 本紀正文 {len(出)} 条 · 卷末考證 {len(校)} 条 · 正文中夾注 {len(夾)} 条（後二者不并入）",
          file=sys.stderr)
