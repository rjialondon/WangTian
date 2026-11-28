# -*- coding: utf-8 -*-
"""三行块之镜 —— 自已铺之版取块，改其注符与缩进，供镜入他版。

〔何以立此器〕0920 手镜 py 时，**三次**把 rust 之白话抄漂了一两个字
  （「行有迟速」／「走得有快有慢」、漏「可」字、漏「之」字），
  皆为「四版同文」之闸当场擒住。**病不在闸，在于地在重打字。**
  故立此器：块之文自源版逐字取出，只换注符与缩进 —— **不经人手重打。**

用法（在别的脚本里）：
    from 三行·镜 import 取
    取("元史:23356", "置所求距算", 版="cpp", 缩=4)   → 返回可直接插入之文
"""
import re, os, importlib.util

本 = os.path.dirname(os.path.abspath(__file__))
根 = os.path.dirname(本)
标 = {"py": "#", "cpp": "//", "c": "//", "rust": "//"}
源版, 源件 = "rust", "授時歷.rs"

def _块():
    路 = os.path.join(根, f"授时历{源版}", 源件)
    前 = 标[源版]
    原式 = re.compile(re.escape(前) + r"〔原\s*(?:([^\s:：]+)[:：])?(\d+)〕(.+)$")
    白式 = re.compile(re.escape(前) + r"〔白〕(.*)$")
    续式 = re.compile(re.escape(前) + r"(\s{2,}\S.*)$")
    行 = open(路, encoding="utf-8").read().split("\n")
    出, i = {}, 0
    while i < len(行):
        m = 原式.search(行[i])
        if not m: i += 1; continue
        键 = (f"{m.group(1) or '元史'}:{m.group(2)}", m.group(3).strip())
        文 = []
        while i < len(行) and 原式.search(行[i]):
            mm = 原式.search(行[i])
            文.append(("原", f"〔原 {mm.group(1)+':' if mm.group(1) else ''}{mm.group(2)}〕{mm.group(3).strip()}"))
            i += 1
        if i < len(行) and 白式.search(行[i]):
            文.append(("白", "〔白〕" + 白式.search(行[i]).group(1)))
            i += 1
            while i < len(行):
                c = 续式.search(行[i])
                if not c or 原式.search(行[i]) or 白式.search(行[i]): break
                文.append(("续", c.group(1))); i += 1
        出[键] = 文
        # 一码多原者，其首原为键；亦以每一原单立其键，便于取用
    return 出

册 = _块()

def 取(锚, 首句, 版, 缩=4):
    """锚 ＝「元史:23356」；首句 ＝ 该块第一条〔原〕之文（可只给前若干字）。"""
    前 = 标[版]; sp = " " * 缩
    # 〔全等优先〕如「加氣應為通積」既是「加氣應為通積滿旬周去之」之前缀、
    #   又自成一块，则取全等者；无全等方取前缀，再无方取含。
    候 = [k for k in 册 if k[0] == 锚 and k[1] == 首句]
    if not 候: 候 = [k for k in 册 if k[0] == 锚 and k[1].startswith(首句)]
    if not 候: 候 = [k for k in 册 if k[0] == 锚 and 首句 in k[1]]
    if len(候) != 1:
        raise SystemExit(f"✗ 锚 {锚} 首句 {首句!r} 命中 {len(候)} 块：{[k[1][:18] for k in 候]}")
    return "\n".join(sp + 前 + t for _, t in 册[候[0]])
