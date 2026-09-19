# -*- coding: utf-8 -*-
"""自藏经阁《元史·曆志》正本逐字取歷經七章术文 —— 不手打，不拟字。

出处：藏经阁/房/礼部/元史.md（正本，一字未改）
用法：python3 歷經原文·取.py         → 歷經原文.tsv（术文）
      python3 歷經原文·取.py --校记   → 点校层之校记

〔三层之分〕本器严守锚点层级，出料分三层不相混：
  ① 元史正文之术文 —— 入 TSV 第四列，一字未改（夹注仍以圆括号存其旧）
  ② 元史正文之数表 —— 只记其行数，不并入术文（数表另有 數表.* 专件）
  ③ 编次与点校之层 —— 分卷标记（## 分卷NNN／元史卷NN）与卷末考證之校记，
     **整段排除**，只在 --校记 时单出。此层係後世所加，不得冒充古籍正文。
"""
import re, sys, os

正本 = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "../../藏经阁/房/礼部/元史.md")
章界 = [("步氣朔第一", 23336), ("步發斂第二", 23378), ("步日躔第三", 23443),
        ("步月離第四", 23670), ("步中星第五", 23847), ("步交會第六", 23893),
        ("步五星第七", 24015), ("〔終〕", 24300)]
术头 = re.compile(r'^(推|求)[^\s，。]{2,12}$')
损字 = re.compile(r'[□▢?？]')                              # OCR 损伤；遇之则标，不补
卷标 = re.compile(r'^元史卷[一二三四五六七八九十百]+$')
卷首 = re.compile(r'^(明翰林學士.*等修|志第[一二三四五六七八九十]+|'
                  r'歷[一二三四五六七八九十]+|授時歷經[上下])$')       # 分卷之卷首题名
考標 = re.compile(r'^元史卷[一二三四五六七八九十百]+考證$')

# 术文之续行係硬换行所断之句，必含术语连接之字；表行与表名行则否。
术字 = set("置以為得滿去加減乘除如命餘即各不其者也法求推內外用之于於則")
# 正本歷經中诸表之名，皆独立成行而无术字。其中二字者（如「氣候」）会被
# 下方「≤2字残尾归术文」之例误拉，故白名单排之。表名係正本客观所有，可枚举。
表名 = {"氣候", "赤道宿度", "黃赤道率", "黃道宿度", "遲疾轉定及積度",
        "黃道十二次宿度", "日出入晝夜刻", "二十八宿距度"}


def 校记(L, a=23336, b=24310):
    """卷末考證之校记。其行亦係硬换行所断，故连段而後以「今…改／增／刪／補」为界切条。
       此段可越章界（卷五十五考證在 24294 之後），故不受章界所限。"""
    段, 在考 = [], False
    for n in range(a - 1, min(b, len(L))):
        x = L[n].strip()
        if not x: continue
        if 考標.match(x): 在考 = True; 头 = n + 1; 串 = ""; continue
        if x.startswith("## ") or 卷标.match(x) or 卷首.match(x):
            if 在考 and 串: 段.append((头, 串))
            在考 = False; continue
        if 在考: 串 += x
    if 在考 and 串: 段.append((头, 串))
    出 = []
    for 头, 串 in 段:
        条 = re.findall(r'.+?今[^今]{0,6}?[改增刪補]', 串)
        余 = 串[sum(len(x) for x in 条):]
        出 += [(头, x) for x in 条]
        if 余.strip(): 出.append((头, 余 + "〔此条未见「今…改」之收，或係正本所断〕"))
    return 出


def 洗(L, a, b):
    """去编次与点校之层（③），返（术文候选行, 校记）。行号皆一并带出。"""
    正, 校, 在考 = [], [], False
    for n in range(a - 1, b - 1):
        x = L[n].strip()
        if not x:
            continue
        if 考標.match(x):
            在考 = True
            continue
        if x.startswith("## ") or 卷标.match(x) or 卷首.match(x):
            在考 = False
            continue
        (校 if 在考 else 正).append((n + 1, x))
    return 正, 校


def 断(行):
    """以「连续三行皆无术字」为表起，单行短句（如「度」「汎積日及分秒」）不致误截。
       若表起之行甚短（**≤2字**）而其前一行係术文，则该行仍係术文尾之硬换行，归术文
       （如「及分」）。四字者多係表名（如「赤道宿度」），不拉。"""
    无 = [not (术字 & set(x)) for x in 行]
    for i in range(len(行) - 2):
        if 无[i] and 无[i + 1] and 无[i + 2]:
            if 0 < i and len(行[i]) <= 2 and not 无[i - 1] and 行[i] not in 表名:
                return i + 1
            return i
    return len(行)


def 取():
    L = open(正本, encoding="utf-8").read().splitlines()
    术 = []
    校 = [("歷經", n, x) for n, x in 校记(L)]
    for i in range(len(章界) - 1):
        章, a = 章界[i]
        b = 章界[i + 1][1]
        正, _ = 洗(L, a, b)
        位 = [k for k, (n, x) in enumerate(正) if 术头.match(x)]
        for j, k in enumerate(位):
            尾 = 位[j + 1] if j + 1 < len(位) else len(正)
            行 = [x for _, x in 正[k + 1:尾]]
            切 = 断(行)
            术.append((章, 正[k][0], 正[k][1], "".join(行[:切]), len(行) - 切))
    return 术, 校


if __name__ == "__main__":
    术, 校 = 取()
    if "--校记" in sys.argv:
        print("#\t歷經·点校层之校记（非元史正文，不得并入术文）")
        print("#章\t行\t校记")
        for 章, n, x in 校:
            print(f"{章}\t{n}\t{x}")
        sys.exit(0)
    print("#\t歷經原文·自元史正本逐字取\t不手打不拟字")
    print("#章\t行\t术名\t原文（夹注仍以圆括号存其旧）\t後附表行数")
    坏 = 0
    for 章, 行, 名, 体, 附 in 术:
        if 损字.search(体):
            坏 += 1
            名 += "〔正本此术有损字·已标〕"
        print(f"{章}\t{行}\t{名}\t{体}\t{附}")
    print(f"#\t共 {len(术)} 术\t有损字者 {坏} 术\t校记 {len(校)} 条", file=sys.stderr)
