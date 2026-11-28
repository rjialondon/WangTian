# -*- coding: utf-8 -*-
"""查四版卷首之行有无在文中再现 —— 0920 重排之训所立。

〔何以立此器〕0920 重排把 rust 之卷首抄了两遍（`//!` 文档十行 ＋ `#![allow]` ＋
  「═══ 諸率 ═══」各两份），而 rust 不报错（`//!` 与 `#![allow]` 在 item 之前重出皆合法）。
  当时「全文非空行集合之差」那一关**确实报了**（增者中列着 `#![allow(…` 与
  「═══ 諸率 ═══」两行），**是我把那张单子整个当作「皆本次所立之章标」掠过去了**。
  故此器不靠人眼扫单，径自判：**卷首之行，不得在文中再现。**

用法：python3 卷首重出·查.py        → 逐版报，有重出则 exit 1
"""
import os, re, sys
本 = os.path.dirname(os.path.abspath(__file__))
根 = os.path.dirname(本)
版 = [("py",   "授时历py/授時歷七章.py"),
      ("cpp",  "授时历cpp/授時歷.hpp"),
      ("c",    "授时历c/授時歷.c"),
      ("c·h",  "授时历c/授時歷.h"),
      ("rust", "授时历rust/授時歷.rs")]
# 卷首＝文首连续之「非实体行」：空行·注·编译指示·引入
首形 = re.compile(r'^\s*($|#!|#\s|//|/\*|\*|\*/|#!\[|#include|#ifndef|#define\s+\S+_H|use\s|import\s|from\s|"""|\'\'\')')

def 卷首之(L):
    出 = []
    for l in L:
        if 首形.match(l) or not l.strip(): 出.append(l); continue
        break
    return 出

坏 = 0
for 名, 路 in 版:
    L = [l.rstrip() for l in open(os.path.join(根, 路), encoding="utf-8").read().split("\n")]
    首 = 卷首之(L); n = len(首)
    後 = L[n:]
    # 只问有实义之行（长过 16 字，且非纯框线）
    # 〔0921 补框字〕旧之框字集只有 `═─—=`，而四版镜像所插之三目用了**框角**
    #   （╔╗╚╝║│├└┌┐）。於是 c 版之 `//  ╚════…` 既在卷首之目、又在卷末之目，
    #   被判作「卷首之行在文中再现」—— **一条假红**。
    #   框线係装饰，不是内容；重出之病要抓的是**内容**重出。故补其字。
    框字 = set("/*#═─—=─╔╗╚╝║│├└┌┐┤┬┴┼ ")
    问 = [l for l in 首 if len(l.strip()) >= 16 and not set(l.strip()) <= 框字]
    重 = sorted({l for l in 问 if l in 後})
    if 重:
        坏 += 1
        print(f"  ❗ {名:5} 卷首 {n} 行，其中 {len(重)} 行在文中再现：")
        for l in 重[:6]: print(f"       {l.strip()[:70]}")
    else:
        print(f"  ✅ {名:5} 卷首 {n} 行（问其 {len(问)} 实行），无一在文中再现")
print(f"\n  ── {len(版)-坏}／{len(版)} 版无卷首重出 ──")
sys.exit(1 if 坏 else 0)
