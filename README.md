# 望天

[English summary ↓](#english)

《授时历》是元代郭守敬等人在 1280 年编成的历法，术文载于《元史·曆志》。
本仓把它的古文、白话、公式和代码并列保存：每一行算法都能顺着出处回到原书的那一句，也能直接拿去算。

仓里有两套东西，分开放：

- **原文版**：照《元史》术文落码，一字不改其法，用四种语言各写一遍（Rust、C++、C、Python），另有三种道码写法。用来校书、上推古代。
- **今修版**：公式一条不动，只把十三个根数用今天的天文实测重新校准。用来看古法的公式在今天还能走多准。

## 凭什么信

三把尺，各管一件事，都可以自己跑：

| 尺 | 管什么 | 怎么验 |
|---|---|---|
| **对书** | 码有没有偷换原文的意思 | 道码每行挂着《元史》原句，检查器逐字核对（術文體 389 句、手写体 383 句全合） |
| **对自家** | 有没有写错 | 四种语言逐行对拍，印相同；道码各版与之逐行比，差在哪一行、为什么差，逐条登账 |
| **对天** | 古人的数量得准不准 | 拿 NASA 的月相表、月食表与 SIMBAD 的星位去量 |

前两把尺只证明实现自洽，不证明天文精度；精度只看第三把。

## 今修准到什么程度

与 NASA、SIMBAD 相比（单位：小时；定数用一段年代，检验用另一段，防止只凑准一头）：

| 项 | 原文 | 今修 |
|---|---|---|
| 定朔 1205–1395 均方根 | 0.92 | **0.26** |
| 定朔 2002–2030 均方根（检验段） | 1.70 | **0.72** |
| 冬至 公元 1–280 平均偏差 | −18.3 | **+0.01** |
| 冬至 1650–1700 平均偏差（检验段） | −6.6 | **+0.06** |
| 冬至 1800–1850 平均偏差（检验段） | −10.8 | **+0.07** |
| 冬至 2001–2030 平均偏差 | −17.8 | **+0.06** |
| 冬至点距箕宿距星 1280–2025 | ≤0.33 度 | **≤0.02 度** |
| 月食 1205–1395 食甚均方根 | 0.88 | **0.24** |
| 月食 1205–1395 报中（NASA 本影食 291 次） | 262 | **268** |

原文的「百年消長」一项，形式被外证证为对，量大了约十二倍：原文每百年消長一分，今修为 0.0832 分（历法之一分是万分之一日，合今 8.64 秒）。
数补不上的也照实列着：月亮的出差、黄白交点的摆动、近日点的移动、宿度随岁差的变化——原公式里本来没有，本仓只指出，不硬补。
详见 [授时历今修/说明](授时历今修/说明.md)。上表可重算：`python3 -B 授时历今修/外证/外证.py`（联网自取数据；2026-11-28 重取重算，与仓中回执逐字相同）。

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

核对仓内文、码及对照资料：

```sh
python3 -B 内查.py
```

还要与外部主阁逐字核对时，显式提供主阁目录：

```sh
python3 -B 内查.py --主阁 /实际路径/藏经阁
```

主阁未提供或原布局下找不到主阁时，此项明确记为「未验」，不算作一致。显式指定的路径不存在、指向本仓副本，或内容有异，均应失败。

`复跑.sh` 是原文四语言的历史复跑入口，不涵盖道码及今修全部验证。缺少某个编译器或 Python 时，对应部分记为「未验」并跳过，不算通过也不算失败；退出码 0 表示已执行的检查全部相合，1 表示有异，2 表示四个版本一个都没能跑。部分旧版复跑脚本会在缺少回执时生成回执；本次迁移使用独立的只读验场核实退出码与迁前、迁后输出，未借旧脚本的绿字替代验收。

单项工具按上表从对应目录调用。例如 `python3 -B 歷經/三行·查.py` 核对古文引句，`python3 -B 本紀朔/本紀朔·对拍.py` 检查朔日。旧记录及源码注释沿用当时的文件名。

## 随仓古籍

依本次人令，选择相关整部书复制随行，保留原目录、全文、行号、来源署名及缺叶补文标记。现携 13 份文件：元史、明史、编年记，以及百家中的十部算书，明细见来路表。迁移时全部与道观主阁对应文件逐字节一致；主阁原件留在道观。

此处的「整部」指现藏完整电子文件，底本已有的缺表、阙文等情况仍按卷首说明保留。代码、文档与古籍各自的许可和署名见 [许可](许可.md)、[NOTICE](NOTICE) 与古籍来路表。

## 道码与外证

道码源码、拼片工具、原句核查、对拍靶及恰算账随仓保留。**道码的器「香炉」以成品随仓，不附源码**：见 `香炉成品/说明.md`。在仓根跑 `sh 香炉成品/取.sh` 解开本机平台的包，四个验器（`授时历dao/验.sh`、`授时历dao/術文體/验.sh`、`授时历dao/手写体/验.sh`、`授时历今修/dao/验.sh`）便能自己找到它；也可用 `XL=/路径/香炉 sh 验.sh` 另指一个，或把香炉放进 `PATH`。找不到香炉时，验器报「未见香炉」并以退出码 2 结束，道码各版仍可读。验器本身要 Python 3。现有 macOS arm64、Linux arm64、Linux x86-64 三包。

最近一次独立验证（2026-11-28，全新 Debian trixie 容器，Linux arm64 与 qemu 模拟之 x86-64 各一趟）：解开成品后不作任何指定，四个验器退出码皆 0——翻译体、術文體、手写体各 470 行与靶逐字相同，另 1 行为已登账的恰算差；今修 446 行相同，另 3 行已登账。成品指纹见 `香炉成品/说明.md`。香炉仍在演进，更新的香炉可能要求道码源码跟着改写，届时以验器的实际输出为准。

今修的外证程序另需观测数据，数据不随本仓附带；它可使用指定数据目录或原有缓存，也可联网获取（NASA 的月相表与月食表、SIMBAD 的星位；SIMBAD 主站不通时自动换镜像）；联网须系统带有 CA 证书，Debian 的精简镜像要另装 `ca-certificates`）。2026-11-28 重新取数重算，输出与仓中回执逐字相同。

## English

**Wangtian** ("gazing at the sky") is a line-by-line reconstruction of the *Shoushi li* (授時曆, "Season-Granting Calendar"), the Chinese calendrical system completed in 1280 by Guo Shoujing and colleagues and preserved in the *History of Yuan* (元史·曆志).

The classical text, a plain-language reading, the formulas and the code are kept side by side, so every step of the algorithm can be traced back to the sentence it comes from.

- **Original version** — follows the *Yuanshi* text without altering its method; written independently in Rust, C++, C and Python, plus three renderings in DaoCode (a Chinese-keyword language; prebuilt runtime included for macOS arm64, Linux arm64 and Linux x86-64, source not included).
- **Recalibrated version** (今修) — the formulas are untouched; only thirteen base constants are re-fitted to modern observations.

Three independent checks, all reproducible:

1. **Against the book** — each DaoCode line carries the *Yuanshi* sentence it implements; a checker matches them character by character.
2. **Against itself** — the four language versions are diffed line by line and must produce identical digests.
3. **Against the sky** — results are compared with NASA lunar-phase and eclipse catalogues and SIMBAD star positions. Only this check says anything about astronomical accuracy.

With recalibrated constants, the RMS error of true new moons over 1205–1395 falls from 0.92 h to 0.26 h; the mean winter-solstice error for 2001–2030 falls from −17.8 h to +0.06 h; lunar-eclipse mid-times improve from 0.88 h to 0.24 h RMS. Constants were fitted on some eras and checked on others. Effects absent from the original formulas (evection, nodal oscillation, perihelion drift) are documented, not patched.

```sh
sh 复跑.sh                  # build all four versions from source, cross-check, run the internal audit
sh 香炉成品/取.sh           # unpack the prebuilt DaoCode runtime
sh 授时历dao/手写体/验.sh   # check a DaoCode version against the reference output
```

Tested on macOS arm64, Linux arm64 and Linux x86-64 (clean GitHub-hosted machines, identical digests). On Windows, use WSL and follow the Linux steps (tested: WSL 2, Ubuntu 24.04, on Windows Server 2025); running natively on Windows is not supported. Documentation and identifiers are in Chinese by design.
Code: Apache-2.0. Prose: CC BY 4.0. Bundled classical texts and the prebuilt runtime have their own terms — see [许可.md](许可.md) and [NOTICE](NOTICE). Author: Jia Runzhang.
