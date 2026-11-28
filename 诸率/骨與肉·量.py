# -*- coding: utf-8 -*-
"""骨与肉之量 —— 授時歷之中，多少是「结构」，多少是「实测」？

〔缘起·人问〕「最原始的授时历的内部公式，极其优雅，是这么判定的么？」
  **「优雅」係审美之判，本观之规矩是：判断要能被量，不能量的要说明白它不能量。**
  故此器只量两件能量的，余者列而不判。

〔一·骨有多小〕三十七率之中，有多少必须实测给定，其余几多由之必然推出。
〔二·肉有多厚〕本歷随身携带多少张实测之表，共多少项。

〔此器所不能量者·须自承〕
  · 「优雅」之为物，半在结构之简，半在**结构管住了多少现象** —— 後者此器不量。
  · 本歷之不齐处（火星独开一格 · 遲疾差既用三次式又用表 · 南北差非纯视差 ·
    九服漏刻係一次近似且明令先实测本地 · 諸段增減差之特例且元史脱其所指 ·
    金水退段之向至今尚阙 · 消長一项糊了三样东西）—— **此器只列其目，不判其轻重。**
"""
import importlib.util as U, io, contextlib, itertools, re, os, sys

根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# 〔0920 栽一次·陈 pyc 之骗〕攻击试验作**同长度**替换（如 250→251），
#   写入与复原若落在同一秒内，则 .pyc 所记之源 mtime 与大小皆「仍然有效」，
#   **复原之後所载的仍是被攻击的那一版** —— 器遂对着一个看不见的中间层说话，
#   而其所报之红，看上去与真伤一模一样。
#   故凡本观之器载本码为模块者，一律禁写字节码并先失效其缓存。
import sys as _sys, importlib as _il
_sys.dont_write_bytecode = True
_il.invalidate_caches()
with contextlib.redirect_stdout(io.StringIO()):
    _sp = U.spec_from_file_location("歷", os.path.join(根, "授时历py", "授時歷七章.py"))
    歷 = U.module_from_spec(_sp); _sp.loader.exec_module(歷)

率名 = """日周 紀法 歲實 朔實 氣策 弦策 土王策 旬周 氣應 閏應 周天分 周天度 半歲周
半歲周日 半周天 象限 盈初縮末限 縮初盈末限 辰法 半辰法 刻法 氣盈 朔虚 沒限 轉終分 轉中 轉應
交終分 交中分 交應 交差 交望 恒星日度 半周天度 半日周 昏明 月平行 歲差""".split()
率 = {n: float(getattr(歷, n)) for n in 率名 if isinstance(getattr(歷, n, None), (int, float))}
eps, 整 = 1e-9, [float(i) for i in range(1, 201)]

def 可推(生):
    得 = {k: 率[k] for k in 生}
    for _ in range(10):
        池 = list(得.values()) + 整; 新 = False
        for a in 率:
            if a in 得: continue
            A = 率[a]
            if any(v is not None and abs(A - v) <= eps * max(1, abs(A))
                   for B in 池 for C in 池
                   for v in (B + C, B - C, B * C, B / C if C else None)):
                得[a] = A; 新 = True; continue
            # 〔0921 補一形·去其整日〕元史诸率多以「分」记，而其率常取「不满一日之餘」
            #   或「补足一日之数」—— 此係**模**，非加减乘除所能致（其式三项：X − n×日周）。
            #   故补二形：A ＝ X mod 日周 · A ＝ 日周 − (X mod 日周)。
            #   〔实证〕沒限 ＝ 日周 − (氣策 mod 日周) ＝ 7815.625 ✅
            #           朔虚 ＝ 日周 − (朔實 mod 日周) ＝ 4694.07  ✅ 皆恰合至末位。
            日 = 率.get("日周")
            if 日 and any(abs(A - v) <= eps * max(1, abs(A))
                          for X in 池 if X > 0
                          for v in (X % 日, 日 - (X % 日))):
                得[a] = A; 新 = True
        if not 新: break
    return set(得)

def 骨():
    生, 得 = [], set()
    while len(得) < len(率):
        最佳 = max(((len(可推(生 + [k])), k) for k in 率 if k not in 得), default=None)
        if 最佳 is None: break
        生.append(最佳[1]); 得 = 可推(生)
    return 生

def 肉():
    s = open(os.path.join(根, "授时历rust", "數表.rs"), encoding="utf-8").read()
    return [(m.group(1), int(m.group(3))) for m in
            re.finditer(r"pub const ([^\s:]+)\s*:\s*\[\s*([^;\]]+);\s*(\d+)\s*\]", s)]

不齐 = [
    ("火星独开一格", "四星之折点共用象限，**独火星另有其限**（盈歷 60.876250）—— 例外，非通则"),
    ("遲疾差二法并用", "既以三次式求差，又以二十八限之 轉定度 表取行度 —— **式与表同用**"),
    ("南北差非纯视差", "汎差起于 4.46 授時度 ＝ 今 4.396°，而今测月之地平视差约 0.95° —— 其所拟揉了别的偏差"),
    ("九服漏刻係一次近似", "以「至日赤纬」为分母线性内插；郭守敬明令「各於所在以儀測驗」先实测本地二至"),
    ("諸段增減差有特例", "伏·退·近留之遲段皆無汎差，各有专法；且**元史未言所加係何段之日差**，明史夾注方补之"),
    ("金水退段之向尚阙", "明史只言其算法未言加減之向，本码暂从实证 —— **至今未决**"),
    ("消長糊了三样", "真回歸年之变约 7% · ΔT 约 7% · **古记自身之误约 86%**，三者皆二次，一个二次项装不下"),
    ("日食之果不入输出", "南北差·東西差·定用分等**算是算了而不进输出**，故无靶可验（见 诸率哑者回执.txt）"),
]

def 源印():
    """诸率之值 ＋ 各表之长 ＋ **本器之源** —— 骨肉之量由此三者定，故以其印代之。
       〔何以立此〕重跑贪心求最小生成集须两分钟余，而内查当随时可跑；
       故内查只核**源未动**，源一动则此条转红，令人重跑。

       〔0921 補本器之源入印·所以然〕初版只盖「诸率之值 ＋ 各表之长」，
         **不盖本器自身** —— 是日补「去其整日」一形（模），骨由 12 变 10，
         而源印纹丝不动，内查照旧全绿。**印不盖器，则改器无痕。**
         今以本文件之 md5 一并入印：改其算法，印即变，内查即红。"""
    import hashlib
    h = hashlib.md5()
    for k in sorted(率): h.update(f"{k}={率[k]!r};".encode())
    for 名, n in 肉(): h.update(f"{名}:{n};".encode())
    h.update("|器|".encode()); h.update(open(os.path.abspath(__file__), "rb").read())
    return h.hexdigest()

if __name__ == "__main__":
    if "--核" in sys.argv:
        纸 = open(os.path.join(根, "诸率", "骨與肉回执.txt"), encoding="utf-8").read() \
             if os.path.exists(os.path.join(根, "诸率", "骨與肉回执.txt")) else ""
        载 = re.search(r"源印\s+([0-9a-f]{32})", 纸)
        今 = 源印()
        合 = bool(载) and 载.group(1) == 今
        print(f"骨與肉回执 {'✅ 源未动' if 合 else '❗ **源已动而回执未跟**，须重跑'}"
              f"（回执 {载.group(1)[:8] if 载 else '?'} ／ 今 {今[:8]}）")
        sys.exit(0 if 合 else 1)
    生 = 骨(); 表 = 肉(); 共 = sum(n for _, n in 表)
    print("骨與肉·量 ── 授時歷之中，多少是结构，多少是实测")
    print(f"  源印 {源印()}　〔诸率之值 ＋ 各表之长 ＋ 本器之源 —— 此三者未动则骨肉之量不变〕\n")
    print(f"  〔骨〕三十七率之中，**必须实测给定者 {len(生)} 个**，其余 {len(率)-len(生)} 个由之必然推出：")
    for i, k in enumerate(生, 1): print(f"     {i:>2}. {k:<10}{率[k]:>16,.4f}")
    print(f"\n  〔肉〕随身之实测表 **{len(表)} 张，共 {共} 项**：")
    for 名, n in 表: print(f"     {名:<18}{n:>5}")
    print(f"\n  〔不齐之目·{len(不齐)} 条·**器只列不判**〕")
    for a, b in 不齐: print(f"     · {a} —— {b}")
    print(f"\n  ── 骨 {len(生)} 率　肉 {len(表)} 表 {共} 项　不齐 {len(不齐)} 条 ──")
