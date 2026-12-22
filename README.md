# 望天

[English summary ↓](#english)

《授时历》是元代郭守敬等人在 1280 年编成的历法，术文载于《元史·曆志》。
本仓把古文、白话、公式和代码并列保存。读者可以沿引文核读原书，也可以直接取代码试算。

仓里有两套东西，分开放：

- **原文版**依据《元史》术文，用 Rust、C++、C、Python 和三种道码写法实现。缺表处的复原依据和不确定性列在[自解之词·册](文档/自解之词·册.md)。
- **今修版**用十三项现代校准值，另校五星之周率与合應。两版都按朔日归中气、按四段取盈缩差。定朔时两版都按逐限月行。

## 凭什么信

三把尺，各管一件事，都可以自己跑：

| 尺 | 管什么 | 怎么验 |
|---|---|---|
| **对书** | 引文与底本是否相合 | 道码的《元史》引句逐字核对（術文體 391 句、手写体 385 句全合） |
| **对自家** | 有没有写错 | 四种语言逐行对拍，印相同；道码各版与之逐行比，差在哪一行、为什么差，逐条登账 |
| **对天** | 古人的数量得准不准 | 拿 NASA 的月相表、月食表与 SIMBAD 的星位去量 |

引句相同仍可能读错，四版同算也可能共用一个误解。天文表可独立复核时刻。

《元史·本纪》世祖至元十八至三十一年（1281–1294）能定年月且通过筛选的 **57 条朔日，史载、原文版与 NASA 回算均同日**。
1283 年七月与 1292 年闰六月两朔在大都地方时刚过午夜，仍较 NASA 回算早约 25 和 20 分钟。
[本纪对拍](本紀朔/本紀朔·对拍回执·1212.txt)和[日界复核](本紀朔/本紀朔·天文外证回执·1212.txt)分列日与时。
把范围扩大至同一时段全部 173 个月朔，原文版与 NASA 有 169 次同日，4 次跨日，见[外证回执](授时历今修/外证/外证回执.txt)。
全书另有 4 对相邻记录按当前读法不相容，涉及 7 条，已[留待核读](本紀朔/本紀朔·疑.tsv)。这与上面的 4 次跨日是两组不同的问题。

## 今修准到什么程度

与 NASA、SIMBAD 相比（单位：小时；定数用一段年代，检验用另一段，防止只凑准一头）：

| 项 | 原文 | 今修 |
|---|---|---|
| 定朔 1205–1395 均方根 | 0.481 | **0.236** |
| 定朔 2002–2030 均方根（检验段） | 1.478 | **0.708** |
| 冬至 公元 1–280 平均偏差 | −18.3 | **+0.01** |
| 冬至 1650–1700 平均偏差（检验段） | −6.6 | **+0.04** |
| 冬至 1800–1850 平均偏差（检验段） | −10.8 | **+0.05** |
| 冬至 2001–2030 平均偏差 | −17.8 | **+0.04** |
| 冬至点距箕宿距星 1280–2025 | ≤0.33 度 | **≤0.02 度** |
| 月食 1205–1395 食甚均方根 | 0.471 | **0.223** |
| 月食 1205–1395 报中（NASA 本影食 292 次） | **292** | **292** |

月相按 NASA 表列 UT 年份取样，1205–1395 年共 2362 朔，2002–2030 年共 359 朔。
月食按 NASA 表列年份选取月偏食和月全食。预报两端各多算一年，食甚均方根只统计各版命中的事件。

今修照用郭守敬的公式，只校数。「消長」一项，原文每百年一分；今修每二十年 0.0162 分，合百年 0.081 分，约为原值的十二分之一（历法之一分是万分之一日，合今 8.64 秒）。
数补不上的也照实列着：月亮的出差、黄白交点的摆动、近日点的移动、宿度随岁差的变化——原公式里本来没有，本仓只指出，不硬补。
详见 [授时历今修/说明](授时历今修/说明.md)。上表可重算：`python3 -B 授时历今修/外证/外证.py`（联网自取数据；2026-12-12 重取重算；2026-12-22 今修改数后再算，箕宿星位因 SIMBAD 不通，以岁差式代算）。

## 三条命令先跑起来

```sh
sh 复跑.sh                    # 四种语言从源码编起，互相对拍，并跑内查（须 python3、rustc、cc、c++）
sh 香炉成品/取.sh             # 解开道码的器（成品：macOS arm64、Linux arm64、Linux x86-64）
sh 授时历dao/手写体/验.sh     # 道码手写体与对拍靶逐行比
```

验过的平台：macOS arm64、Linux arm64、Linux x86-64（三者皆在 GitHub 的干净机器上实跑，四种语言之印相同）。

**Windows 请用 WSL**：在 WSL 里按 Linux 的做法跑即可，用的就是 Linux x86-64 的成品包。实测于 Windows Server 2025 上的 WSL 2、Ubuntu 24.04：总复跑与道码诸验皆合。直接在 Windows 上（不经 WSL）跑不通，暂不支持。

本仓于 2026-11-27 从原所在的大仓迁出，独立成仓，沿用原有「望天」分支的历史。GitHub 仓库为 [Wangtian](https://github.com/rjialondon/Wangtian)。

## 从哪里读

| 内容 | 入口 |
|---|---|
| 原文授时历的四种实现 | `授时历rust/`、`授时历cpp/`、`授时历c/`、`授时历py/` |
| 历经原文、校记、公式及三行对照 | [歷經](歷經/) |
| 《元史·本紀》朔日校验 | [本紀朔](本紀朔/)，同放取文、靶表、对拍、外证与回执 |
| 四版互验与补拍 | [验算](验算/) |
| 诸率、消长、骨與肉与量名 | [诸率](诸率/) |
| 道码的翻译体、術文體、手写体 | `授时历dao/` |
| 今修实现与勘订依据 | `授时历今修/` |
| 古籍副本及来路 | `藏经阁/`、[所携古籍·来路](文档/所携古籍·来路.md) |
| 交付与历次施工记录 | [交付清单](文档/交付清单.md)、[说明·望天分支](文档/说明·望天分支.md) |

原文版与今修版分别保存。多语言对拍验证实现之间是否自洽；天文精度还须结合独立观测资料检验。历史记录中的旧目录、旧印及当时验收数字，按各自日期理解。

## 本地运行

以下命令在仓根执行，编译产物放入临时目录。须有 Python 3、Rust 编译器；总复跑另须 C 编译器（`cc`）与 C++17 编译器（`c++`）。只用各语言之标准库，不须 cargo、make、pip。Python 须带完整标准库——Debian 的 `python3-minimal` 缺 `shutil`，可跑 py 版自验，不足以跑内查。实测可过的版本：macOS 上 Python 3.14.7、rustc 1.98.1；Linux arm64 与 x86-64（Debian trixie；x86-64 为 qemu 模拟）上 Python 3.13.5、gcc／g++ 14.2.0、rustc 1.85.1；GitHub 机器上 Ubuntu 26.04（x86-64）Python 3.14.4、gcc 15.2.0、rustc 1.100.0，Ubuntu 24.04（arm64）Python 3.12.3、gcc 13.3.0，macOS 26（arm64）Python 3.15.2、Apple clang 21.0.0；WSL 2 之 Ubuntu 24.04 上 Python 3.12.3、gcc 13.3.0、rustc 1.75.0。

```sh
python3 -B 授时历py/授時歷七章.py
python3 -B 授时历今修/py/授時歷今修.py

WT_BUILD=$(mktemp -d)
rustc -O --edition 2021 授时历rust/主.rs -o "$WT_BUILD/授时历"
"$WT_BUILD/授时历"
"$WT_BUILD/授时历" --对拍
```

跨甲子置闰和年界取月可用 `python3 -B 验算/年界·验.py` 单独复验。它会编译原文与今修各版，逐年核对 1281–1368 年的中气归属和具名月朔。加上 `--香炉 /实际路径/香炉` 可同时复核这一时段的道码三体和今修道码。

各版互拍只能查出彼此不同，查不出一起读错。`python3 -B 验算/读法·验.py` 用古书自载的算例来验读法：《明史》五星积差表、朱載堉所推二十次日月食、明史所记两次日食。`python3 -B 授时历今修/外证/五星外证.py` 以今之行星轨道验五星合日之时，皆不须联网。

核对仓内文、码及对照资料：

```sh
python3 -B 内查.py
```

还要与外部主阁逐字核对时，显式提供主阁目录：

```sh
python3 -B 内查.py --主阁 /实际路径/藏经阁
```

主阁未提供或原布局下找不到主阁时，此项明确记为「未验」，不算作一致。显式指定的路径不存在、指向本仓副本，或内容有异，均应失败。

`复跑.sh` 是原文四语言的历史复跑入口，不涵盖道码及今修全部验证。缺少某个编译器或 Python 时，对应部分记为「未验」并跳过，不算通过也不算失败；退出码 0 表示已执行的检查全部相合，1 表示有异，2 表示四个版本一个都没能跑。各版复跑默认只核对回执，缺件或程序失败会报错。确认输出应变后，才在相应版本目录显式用 `sh 复跑.sh --更` 更新。

单项工具按上表从对应目录调用。例如 `python3 -B 歷經/三行·查.py` 核对古文引句，`python3 -B 本紀朔/本紀朔·对拍.py` 检查朔日。旧记录及源码注释沿用当时的文件名。

## 随仓古籍

依本次人令，选择相关整部书复制随行，保留原目录、全文、行号、来源署名及缺叶补文标记。现携 13 份文件：元史、明史、编年记，以及百家中的十部算书，明细见来路表。迁移时全部与道观主阁对应文件逐字节一致；主阁原件留在道观。

此处的「整部」指现藏完整电子文件，底本已有的缺表、阙文等情况仍按卷首说明保留。代码、文档与古籍各自的许可和署名见 [许可](许可.md)、[NOTICE](NOTICE) 与古籍来路表。

## 道码与外证

道码源码、拼片工具、原句核查、对拍靶及恰算账随仓保留。**道码的器「香炉」以成品随仓，不附源码**：见 `香炉成品/说明.md`。在仓根跑 `sh 香炉成品/取.sh` 解开本机平台的包，四个验器（`授时历dao/验.sh`、`授时历dao/術文體/验.sh`、`授时历dao/手写体/验.sh`、`授时历今修/dao/验.sh`）便能自己找到它；也可用 `XL=/路径/香炉 sh 验.sh` 另指一个，或把香炉放进 `PATH`。找不到香炉时，验器报「未见香炉」并以退出码 2 结束，道码各版仍可读。验器本身要 Python 3。现有 macOS arm64、Linux arm64、Linux x86-64 三包。

2026-12-12 在 macOS arm64 以随仓香炉验过四版。原文三体各 560 行，559 行逐字同，另 1 行为已登记的末位差。今修 538 行中 535 行逐字同，另 3 行已登记。四版均通过精确分数验算。此次未复验 Linux。

旧版独立验证（2026-11-28，全新 Debian trixie 容器，Linux arm64 与 qemu 模拟之 x86-64 各一趟）：解开成品后不作任何指定，四个验器退出码皆 0——翻译体、術文體、手写体各 470 行与靶逐字相同，另 1 行为已登账的恰算差；今修 446 行相同，另 3 行已登账。成品指纹见 `香炉成品/说明.md`。香炉仍在演进，更新的香炉可能要求道码源码跟着改写，届时以验器的实际输出为准。

今修的外证程序另需天文表数据，数据不随本仓附带；它可使用指定数据目录或原有缓存，也可联网获取（NASA 的月相表与月食表、SIMBAD 的星位；SIMBAD 主站不通时自动换镜像）；联网须系统带有 CA 证书，Debian 的精简镜像要另装 `ca-certificates`）。2026-12-12 重新取数重算，输出与仓中回执逐字相同。

## English

**Wangtian** ("gazing at the sky") is a line-by-line reconstruction of the *Shoushi li* (授時曆, "Season-Granting Calendar"), the Chinese calendrical system completed in 1280 by Guo Shoujing and colleagues and preserved in the *History of Yuan* (元史·曆志).

The classical text, a plain-language reading, the formulas and the code are kept side by side, so every step of the algorithm can be traced back to the sentence it comes from.

- **Original version** — Rust, C++, C, Python and three DaoCode renderings implement the *Yuanshi* procedures. The missing lunar speed table is reconstructed from published research.
- **Recalibrated version** (今修) — thirteen parameters, plus the synodic periods and epoch offsets of the five planets, were fitted to astronomical data. The formulas are those of the original version. Both versions use the same rules for solar corrections and month boundaries.

All 57 eligible new-moon dates in the imperial annals for 1281–1294 agree with the reconstruction and the NASA catalogue in Dadu local mean time. Across all 173 lunar months in that period, the reconstruction and NASA agree on the day in 169 cases.

Three checks can be reproduced locally.

1. **Against the book** — a checker compares the DaoCode quotations with the *Yuanshi* text character by character.
2. **Against itself** — the four language versions are diffed line by line and must produce identical digests.
3. **Against the sky** — results are compared with NASA lunar-phase and eclipse catalogues and SIMBAD star positions. Only this check says anything about astronomical accuracy.

For 2,362 new moons in 1205–1395, the RMS timing errors are 0.481 h for the reconstruction and 0.236 h for the recalibrated version. For lunar eclipses, the respective RMS errors are 0.479 h and 0.244 h across 268 and 269 matched events out of 292. The comparison includes differences in both the parameters and the lunar speed formula.

```sh
sh 复跑.sh                  # build all four versions from source, cross-check, run the internal audit
sh 香炉成品/取.sh           # unpack the prebuilt DaoCode runtime
sh 授时历dao/手写体/验.sh   # check a DaoCode version against the reference output
```

Tested on macOS arm64, Linux arm64 and Linux x86-64 (clean GitHub-hosted machines, identical digests). On Windows, use WSL and follow the Linux steps (tested: WSL 2, Ubuntu 24.04, on Windows Server 2025); running natively on Windows is not supported. Documentation and identifiers are in Chinese by design.
Code: Apache-2.0. Prose: CC BY 4.0. Bundled classical texts and the prebuilt runtime have their own terms — see [许可.md](许可.md) and [NOTICE](NOTICE). Author: Jia Runzhang.
