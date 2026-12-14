# -*- coding: utf-8 -*-
"""四版对拍回执·生 —— **由实跑生**，不手打一个数。

〔0922 立此器之由〕此前之四版对拍回执（0919·0920·0921 三份）皆**手打**：
  其 md5 係跑後抄入，尚可；而其「靶」一节之判语（如「NASA 月相表……本码合天文 10/10」）
  **係手书之断**。0922 天文外证改为实算，得 **9/10**（六月不合，差 1.92 时而恰跨子正）——
  **手书之「10/10」无从自知其错。**
  与 `本紀朔·天文外证.py` 之死字典、四版之 0919 跑机回执 同病：**看着像凭据，其实是照片。**
  故此器：编四版 → 实跑 → 取其印与其数 → 印出。**判语由数而生。**

〔所需〕rustc · c++ · cc · python3（与 复跑.sh 同）。
用法：python3 验算/四版对拍回执·生.py > 验算/四版对拍回执·MMDD.txt
"""
import hashlib, os, re, subprocess, sys, tempfile, datetime

根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = tempfile.mkdtemp()
md5 = lambda b: hashlib.md5(b).hexdigest()

编 = {"rust": ["rustc", "-O", "--edition", "2021", "-o", f"{T}/rust", "主.rs"],
      "cpp":  ["c++", "-std=c++17", "-O2", "-o", f"{T}/cpp", "授時歷.cpp"],
      "c":    ["cc", "-std=c11", "-O2", "-o", f"{T}/c", "主.c", "授時歷.c", "數表.c", "-lm"]}

def 跑(argv, cwd):
    r = subprocess.run(argv, cwd=cwd, capture_output=True)
    if r.returncode: raise SystemExit(f"❗ 跑不过：{' '.join(argv)}\n{r.stderr.decode()[:400]}")
    return r.stdout

主, 補, 默 = {}, {}, {}
for v, cmd in 编.items():
    d = os.path.join(根, f"授时历{v}")
    跑(cmd, d)
    o = 跑([f"{T}/{v}", "--对拍"], d); 主[v] = (md5(b"".join(sorted(o.splitlines(True)))), o.count(b"\n"))
    o = 跑([f"{T}/{v}", "--補拍"], d); 補[v] = (md5(o), o.count(b"\n"))
    默[v] = 跑([f"{T}/{v}"], d).decode("utf-8", "replace")
o = 跑([sys.executable, "授时历cpp/对拍·取py.py"], 根)
主["py"] = (md5(b"".join(sorted(o.splitlines(True)))), o.count(b"\n"))
o = 跑([sys.executable, "验算/補拍·取py.py"], 根); 補["py"] = (md5(o), o.count(b"\n"))

def 条(t): return [l for l in t.split("\n") if re.match(r"\s*[✅❗❓]", l)]
外 = 跑([sys.executable, "本紀朔/本紀朔·天文外证.py"], 根).decode()
紀 = 跑([sys.executable, "本紀朔/本紀朔·对拍.py"], 根).decode()

今 = datetime.date.today().strftime("%m%d")
print(f"四版对拍回执 · {今}　〔由 四版对拍回执·生.py 实跑而生 —— 此纸无一个手打之数〕\n")
皆合 = True
for 题, 表 in (("主对拍", 主), ("補拍", 補)):
    行 = {n for _, n in 表.values()}
    print(f"── {题}（{'／'.join(str(x) for x in sorted(行))} 行）──")
    for v in ("py", "cpp", "c", "rust"): print(f"  {v:5} {表[v][0]}")
    同 = len(set(表.values())) == 1 and 0 not in 行
    皆合 = 皆合 and 同
    print(f"  {'✅ 四版同印' if 同 else '❗ **四版不同印**'}\n")
print("── 默认之跑·判之条（凡 ✅❗❓ 起首之行，不论带「载」否）──")
for v in ("rust", "cpp", "c"):
    c = 条(默[v]); print(f"  {v:5} {len(c)} 条　✅ {sum('✅' in x for x in c)} · ❓ {sum('❓' in x for x in c)} · ❗ {sum('❗' in x for x in c)}")
print()
m = re.search(r"同靶相较\**（元史有载之 (\d+) 月）：元史 (\d+)／(\d+)\s+\**本码 (\d+)／(\d+)", 外)
n = re.search(r"本码之全（十二月皆推）：\*\*(\d+)／(\d+)\*\*", 外)
k = re.search(r"行用之内 (\d+)／(\d+)\s+行用之前 (\d+)／(\d+)", 紀)
print("── 外靶（实跑所得）──")
if k: print(f"  元史本紀之朔　行用之内 {k.group(1)}／{k.group(2)} · 行用之前 {k.group(3)}／{k.group(4)}")
if m or n:
    print("  NASA 六千年月相表 1282（正月用于对齐干支）")
    if m: print(f"    同靶相较（元史有载之 {m.group(1)} 月）：元史 {m.group(2)}／{m.group(3)} · 本码 {m.group(4)}／{m.group(5)}")
    if n: print(f"    本码十二月全推：{n.group(1)}／{n.group(2)}")
for 名, 式 in (("NASA 月相表", m), ("十二月全推", n), ("本紀朔", k)):
    if not 式: print(f"  ❗ 取 {名} 之数不得 —— 其器之出式或已改，此器须随之")
if not (皆合 and m and n and k): sys.exit(1)
