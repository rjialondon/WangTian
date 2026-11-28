# -*- coding: utf-8 -*-
"""诸率哑者之验 —— 逐个改动本歷之率，看输出**变不变**。

〔何以立此器·此係本支最该给外人看的一条〕
  一件码「有没有被跑到」，与它「跑出来的数有没有进输出」，是两回事；
  而「进了输出」与「被靶验过」，又是两回事。
  **改之而输出全无变化者，谓之「哑」** —— 它纵然写错，四版对拍全同、
  自洽校验全绿、所有靶照过 —— **错了也没人看得出来**。
  故此器所报之哑者，即本支**最不可信之处**，须明白标出，不得含糊。

〔法〕逐个取 `pub const 名 = 数`，先改 ×1.0001（整数则 +1），
  若输出不变，再试 ×1.5、×0.5 —— **两者皆不变方判为哑**，
  以别「真没用到」与「阈值未被跨过」（後者係一次小扰动不足以翻转分支，非哑）。

〔此器之限〕它只验「输出变不变」，不验「变得对不对」；
  且只动 pub const，不动表、不动式。**非哑者不等于已验，只等于可观测。**

用法：python3 诸率·哑者·验.py            # 跑一趟并重写回执
      python3 诸率·哑者·验.py --核       # 只核回执是否配得上当下之码（快）
"""
import re, subprocess, os, sys, hashlib

根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
源场 = os.path.join(根, "授时历rust")
件 = ["授時歷.rs", "數表.rs"]

# 〔0921 正一隐患〕此器之法係**逐率改数、重编、看输出变不变**。
#   旧法之「场」即**真源**（授时历rust 本身），改写而後以 try/finally 还原 ——
#   寻常之失固可保，而**保不了进程被杀**（机器睡·编译卡死·外力终止）：
#   一旦半途而止，**源即留在扰动态**，而其扰动係逐字改数 ——
#   **一个被改错的率留在源里，比什么都难查**（它不报错、不崩、只是算错）。
#   〔何以今日方见〕0921 改週为周之後逐件核比，忽见 rust 之 半歲周 由 1826212.5
#   变作 1826395.121，一惊；追之乃知係本器正跑而读了其扰动之一瞬。
#   **码本身无恙，而隐患是真的。**
#   今改：整器在**副本**上跑，真源一字不碰。副本置于临时之地，跑毕自去。
import shutil, tempfile
_临 = tempfile.mkdtemp(prefix="哑者·")
场 = os.path.join(_临, "授时历rust")
shutil.copytree(源场, 场)
回执 = os.path.join(根, "诸率", "诸率哑者回执.txt")

def 码印():
    h = hashlib.md5()
    for f in 件 + ["主.rs"]:
        h.update(open(os.path.join(源场, f), "rb").read())   # 〔码印取**真源**，非副本〕
    return h.hexdigest()

# 〔0922 正一时序之漏〕旧式於**跑毕**方取码印写入回执 —— 而所扰者係**开跑时复制之副本**。
#   跑之中途若有人改了真源（0922 正有此事：本器後台跑着，地往 主.rs 补了二条自验），
#   回执便**盖着新码之印，装着旧码之判**；内查一比「印合」即放过。
#   **印要取在「所验之物被取走」的那一刻，不在「写回执」的那一刻。**
#   今於复制副本之同时取之（见下 _始印），跑毕径用之。
_始印 = 码印()          # 紧随副本之复制而取 —— 其间无耗时之事

def 造跑(标):
    r = subprocess.run(["rustc", "--edition", "2021", "-O", "主.rs", "-o", f"/tmp/哑{标}"],
                       capture_output=True, cwd=场)
    if r.returncode: return None
    # 〔0921 正一误〕旧法只跑**默认输出**，而四版对拍所比者係 `--对拍` 之 TSV ——
    #   二者不是同一张纸。於是 半歲周度 被判为「哑」（谓改之输出零变化），
    #   而实测改之一数，**対拍差九十八行**。
    #   「哑」之判本为告诫读者「此率纵然写错亦无从察觉」—— 判错了方向，
    #   等于给一个其实受验之率发了张「无人看管」的条子。**今二路并跑、并比。**
    甲 = subprocess.run([f"/tmp/哑{标}"], capture_output=True).stdout
    乙 = subprocess.run([f"/tmp/哑{标}", "--对拍"], capture_output=True).stdout
    丙 = subprocess.run([f"/tmp/哑{标}", "--補拍"], capture_output=True).stdout
    return 甲 + b"\n--II--\n" + 乙 + b"\n--III--\n" + 丙

if "--核" in sys.argv:
    if not os.path.exists(回执): print("❗ 无回执 —— 须先跑一趟"); sys.exit(1)
    载 = re.search(r"码印\s+([0-9a-f]{32})", open(回执, encoding="utf-8").read())
    今 = 码印()
    合 = bool(载) and 载.group(1) == 今
    print(f"诸率哑者回执 {'✅ 配得上当下之码' if 合 else '❗ **回执陈旧**，码已变而未重验'}"
          f"（回执 {载.group(1)[:8] if 载 else '?'} ／ 今 {今[:8]}）")
    sys.exit(0 if 合 else 1)

基 = 造跑("基")
assert 基 is not None, "本码自身编译不过"
结 = []
for f in 件:
    s0 = open(os.path.join(场, f), encoding="utf-8").read()
    for m in re.finditer(r"^pub const ([^\s:]+):\s*([^=]+?)\s*=\s*([0-9][0-9_.]*)\s*;", s0, re.M):
        名, 型, 值 = m.group(1), m.group(2).strip(), m.group(3)
        try: v = float(值.replace("_", ""))
        except ValueError: continue
        整 = ("i" in 型 or "u" in 型)
        状 = None
        for 倍 in (1.0001, 1.5, 0.5):
            新 = str(int(v * 倍) + (1 if 倍 == 1.0001 else 0)) if 整 else f"{v*倍:.10g}"
            s1 = s0[:m.start(3)] + 新 + s0[m.end(3):]
            try:
                open(os.path.join(场, f), "w", encoding="utf-8").write(s1)
                o = 造跑("m")
            finally:
                open(os.path.join(场, f), "w", encoding="utf-8").write(s0)
            if o is None: 状 = "编译不过"; break
            if o != 基: 状 = "可观测"; break
            状 = "哑"
        结.append((名, 状))

哑 = [n for n, r in 结 if r == "哑"]
坏 = [n for n, r in 结 if r == "编译不过"]
纸 = [f"诸率哑者回执　码印 {_始印}", "",
      f"共验 {len(结)} 率　可观测 {sum(1 for _,r in 结 if r=='可观测')}　**哑 {len(哑)}**　扰之即编译不过 {len(坏)}",
      "", "〔哑者 —— 改之而输出全无变化，故纵然写错亦无从察觉〕"]
nm = {"月閏_載": "两读并陈之备数〔0922：已入默认之自验，今不复哑〕",
      "沒限": "係 沒日() 所用，而沒日之果不入输出",
      "氣盈": "同上（沒日）", "朔虚": "係 滅日() 所用，滅日之果不入输出",
      "正交": "係日食正交中交限度所用，日食诸差之果不入输出",
      "中交": "同上", "北極出地": "元史所载大都之北極出地；九服漏刻() 以去赤道内外度与至夜刻为参，不径取之 —— 录之以存其文〔0922 正：旧由作「此函主.rs 全未唤」，今補拍已唤之，而北極出地仍哑，其由在此〕",
      "半歲周日": "係南北差·東西差所用，其果不入输出"}
for n in 哑: 纸.append(f"  {n:<10} {nm.get(n,'（未详其由，须查）')}")
纸 += ["", "〔扰之即编译不过者 —— 其值入了常量求值之境，本器验不得，别论〕"] + [f"  {n}" for n in 坏]
open(回执, "w", encoding="utf-8").write("\n".join(纸) + "\n")
shutil.rmtree(_临, ignore_errors=True)      # 副本自去；纵不去亦在临时之地，不污真源
print("\n".join(纸))
