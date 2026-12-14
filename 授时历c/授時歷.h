/* 授時歷 · 歷經七章 —— 依《元史·曆志》原文直译（C 版）
 *   出处：藏经阁/房/礼部/元史.md
 *
 * 【四代同物】
 *   py 版（授时历py/）、cpp 版（授时历cpp/）、本 C 版、rust 版（授时历rust/），
 *   四者互为靶。四版皆同一作者所写，**非严格意义之独立四代**：对原文之理解错会随之而来。
 *   然四者语言约束迥异（C 无 vector/string/引用/默认参数/namespace），
 *   逼令重组一遍，故**藏在语言习惯里的错更易挤出**。
 *   〔0922 勘〕此处原作「三代同物…三者互为靶」—— C 版立时 rust 尚未有，其後 rust 至而此未随。
 *
 * 【骨必中文】标识符即原文之名。C99 起 UCN 标识符入标准，
 *   clang/gcc 直书汉字亦可（-std=c99 -Wall -Wextra -pedantic 无警）。
 *
 * 【零依赖】只用 stdio/stdlib/string/math。
 */
#ifndef 授時歷_H
#define 授時歷_H
#include "數表.h"

/* ── 步氣朔第一（元史:23339-23355）── */
#define 日周   10000
#define 紀法   60
#define 曆元   1281              /* 至元十八年歲次辛巳為元 */
/* 〔0920 内修·上考下算之界统一于 曆元〕前此三版以 曆元冬至年（＝1280）为界，
 *   而 py 版以 曆元（＝1281）为界 —— **四版表述不一，唯 1281 一年判归不同**。
 *   彼处二法同值（天正冬至 己未600 · 天正經朔 戊戌8750 · 閏餘 201850），
 *   故四版对拍恒同而其歧不觉 —— **此正係对拍照不出之类**。
 *   元史:23337「至元十八年歲次辛巳**為元**」：界在曆元；1280 係推得之数，不得为界。
 *   今统一作 曆元，并删 曆元冬至年 之常量。 */
extern const long 歲實;          /* 3652425 */
extern const double 朔實, 氣策, 弦策;
extern const long 氣應, 閏應, 旬周;

/* ── 步發斂第二（元史:23379-23383）── */
extern const double 土王策;
#define 辰法   10000
#define 半辰法 5000
#define 刻法   1200

/* ── 步日躔第三（元史:23444-23452）── */
extern const long 周天分;
extern const double 周天度, 半歲周, 半歲周日, 半周天, 象限;
extern const double 盈初縮末限, 縮初盈末限;
typedef struct { double 立差, 平差, 定差; } 三次差;
extern const 三次差 盈, 縮;

/* ── 步月離第四（元史:23671-23683）── */
extern const double 轉終分, 轉中, 轉應, 轉差, 月平行;
#define 初限 84
#define 中限 168
#define 周限 336
extern const 三次差 遲疾;
extern const double 限數, 限分, 太陽每限行;
extern const double 轉定度[28];

/* ── 勘檔 ── 默认「原文」 */
typedef struct { long 周天分; int 消長每; int 消長每下; } 勘;  /* 消長每 ＝ 0 谓不用消長 */
extern const 勘 原文, 新勘, 無消長, 分向;   /* 分向：上推从郭·下算从勘，本观所造，详見 授時歷.c */
int 消長每於(int 年, 勘 k);

/* ── 步氣朔 ── */
long   距算(int 年);
long   中積(int 年, 勘 k);
void   天正冬至(int 年, 勘 k, int *日, double *分);
void   天正經朔(int 年, 勘 k, int *日, double *分, double *閏餘, long *积);
int    次氣(int 年, 勘 k, int n, int *日出, double *分出);   /* 返回所出之数 */

/* ── 干支·刻时（缓冲须 >= 32 字节）── */
void   干支(long n, char *出);
void   刻时(double 分, char *出);

/* ── 步日躔 ── */
double 盈縮差(double 入歷分, int *盈否);
double 入盈縮(double 閏餘);

/* ── 步月離 ── */
double 遲疾差(double 入轉分, int *疾否, double *行度);
double 入轉(long 积, double 閏餘, int 年);
double 定限行度(double 轉定度值, int 以分);
double 朔弦望限行度(double 入轉分);
double 遲疾限下行度(double 轉定度值);
double 入定限行度(double 轉定度值);

typedef struct {
    double 經, 定, 盈縮, 遲疾, 行度, 改正;
    int    盈否, 疾否;
} 朔位;
int    定朔(int 年, 勘 k, int n, 朔位 *出);      /* 返回所出之数 */

/* ── 步日躔第三之余 · 黃赤道互换（元史:23596-23653）── */
double 黃道積度轉赤道(double L);
double 赤道積度轉黃道(double A);
double 宿周天(void);
void   命宿(double 积, char *出);

/* ── 步中星第五（元史:23856-23892）── */
extern const double 北極出地, 冬至去極, 夏至去極, 冬至晝, 夏至晝;
extern const double 昏明, 恒星日度, 半日周;
extern const double 半恒星日度, 半周天;
double 入限(double 黃道積度, int *外);
double 去極度(double 黃道積度, double *δ, int *外);
double 半晝夜分(double 黃道積度);
void   晝夜刻(double 半夜分, double *晝, double *夜);
void   日出入晨昏(double 半夜分, double *日出, double *日入, double *晨, double *昏);
void   更點率(double 晨分, double *更率, double *點率);
void   更點辰刻(int 更, int 點, double 昏分, double 更率, double 點率, char *出);
void   距中度更差度(double 晨分, double *距中分, double *距中度, double *更差度);
int    昏明五更中星(double 晨分, double 午中赤道日度, char 出[6][48]);
void   九服漏刻(double 去赤道内外度, double 至夜刻, double *夜刻, double *晝刻, double *至差刻);

/* ── 步交會第六（元史:23894-24014）── */
extern const double 交終分, 交中分, 交差, 交望, 交應, 交終度, 交中度;
extern const double 正交, 中交, 日食陽歷限, 日食陽歷定法, 日食陰歷限, 日食陰歷定法;
extern const double 月食限, 月食定法, 後準, 前準, 交終日;
double 入交(long 积, double 閏餘, int 年);
double 交定度(double 入交分, double 盈縮, int 盈否);
double 半晝分(double 入盈縮歷定度, int 盈否);
double 食甚定分(double 定分, int 月食, double *距午, const char **位);
double 南北差(double 定度, double 距午定分, double 半晝, int *号);
double 東西差(double 定度, double 距午定分, int *号);
int    差之加減(int 盈否, double 定度, int 陰, int 前, int 南北, int 中前);
double 日食去交(double 交定, double 正交限, double 中交限, int *陰, int *前);
double 月食去交(double 交定, int *陰, const char **前後);
double 食分(double 去交, int 陰, int 月食);
double 定用分(double 食分值, double 行度, int 月食);
typedef struct { double 初虧, 食既, 食甚, 生光, 復圓, 定用, 既内, 既外; int 既; } 五限位;
五限位 月食五限(double 食分值, double 行度, double 甚分);
const char *食所起(double 食分值, int 陰, int 月食);
double 帶食所見(double 食甚分, double 日出入分, double 初虧, double 復圓,
                double 所食分, double 用分);
typedef struct { int 月, 望, 日; double 定分, 甚分, 交定, 去交, 食分, 行度, 定度;
                 int 陰, 前; double 初虧, 復圓, 定用; int 既; const char *所起; } 交位;
int 交食(int 年, 勘 k, int n, 交位 *出);   /* 出须容 2n；返回所出之数 */

/* ── 步月離第四之余 · 白道交周（元史:23757-23838）── */
void   朔後平交(long 积, double 閏餘, int 年, double *平交日, double *平交入轉);
void   正交日辰(int 年, 勘 k, int *日辰, double *分, double *平交日);
double 正交黃道月度(int 年, 勘 k, double *距後度);
double 正交二至後限(double 冬至距正交積度, int *冬至後);
void   定差距差定限度(double 初末限, int 冬至後, double *定差, double *距差, double *定限度);
double 白道出入赤道(double 定差, int 冬至後, double *白定差);
double 白道去極度(double 交後初末限, double 白定差, int 正交後, double *内外度);

/* ── 步五星第七（元史:24016-24299）── */
double 五星盈縮差(const char *星, double 入歷度, int *盈否);
double 平合(const char *星, int 年, 勘 k, double *後合分);
double 入歷(const char *星, int 年, 勘 k, double 後合分);
typedef struct { double 中積, 入歷, 盈縮; int 盈否; double 定積, 分; char 日辰[32]; } 平合位;
平合位 平合定積(const char *星, int 年, 勘 k);
int    諸段平行分(const char *星, double *出);
typedef struct { const char *名; double 平行分, 增減差, 初日行, 末日行, 日差; } 段差位;
int    諸段增減差(const char *星, 段差位 *出);
int    每日星行(const char *星, int 段序, double *出, int 上限);
double 見伏入盈縮歷(double 定積日, int *盈);
double 定合見伏汎積(const char *星, double 定積日, double 盈縮差值, int 盈否,
                    double 行差, int 退合);
double 見伏行差(const char *星, double 段初日星行分, double 段初日太陽行分,
                int 退合, int 水夕伏晨見);
double 太陽盈縮積(double 定積日, int *盈否);
double 太陽行度(double 入歷分);
typedef struct { double 汎積, 行差, 太陽積; int 太陽盈;
                 double 距合差日, 距合差度, 定積, 定星, 分; char 日辰[32]; } 定合位;
定合位 定合定積定星(const char *星, int 年, 勘 k, int 退合);
double 木火土定見伏(const char *星, double 汎積, int 見, int 晨, double 行差);
double 金水定見伏(const char *星, double 汎積, int 見, int 晨, double 行差,
                  double 太陽積, int 太陽盈);

/* ── 步發斂第二之余（元史:23384-23443）── */
extern const double 月閏_載;
double 月閏(void);
typedef struct { const char *名, *行; int 日; double 分; } 用事位;
int    五行用事(int 年, 勘 k, 用事位 *出);
int    中氣去經朔(int 年, 勘 k, int n, double *出);
typedef struct { const char *氣; int 序; const char *候; int 日; double 分; } 候位;
int    逐候(int 年, 勘 k, 候位 *出);   /* 出须容 72 */

#endif

/* ── 〔0919 補〕本版原漏之率與數表 —— 照 py 版補（旧题「歷經八十六术之餘」，其数已正作九十三） ── */
/* 沒滅二率與周應（元史:23351-23353, 23449。本版原漏） */
extern const double 沒限, 氣盈, 朔虚, 半象;
extern const long   周應;

int    沒日(double 氣日, double 氣分, double *出);      /* 有沒返 1，否則 0 */
int    滅日(double 經朔日, double 朔分, double *出);
const char *命宿於(double 积, const 宿位 *表, int n,
                   const char *起宿, double 起度, double *度出);
long   周天分於(int 年, 勘 k);
double 冬至赤道日度(int 年, 勘 k, const char **宿, double *宿度);
int    四正赤道日度(int 年, 勘 k, const char *名[4], const char *宿[4], double 度[4]);
int    四正赤道宿度(int 年, 勘 k, const char *名[4], const char *宿[4], double 度[4]);
double 冬至加時黃道日度(int 年, 勘 k, const char **宿);
double 黃赤道差(int 年, 勘 k);
double 四正定象度(int 年, 勘 k);
double 黃道積度於(const char *宿, double 度);
int    四正加時黃道日度(int 年, 勘 k, const char *名[4], const char *宿[4],
                        double 度[4], double *定象);
int    四正晨前夜半日度(int 年, 勘 k, const char *名[4], double 日[4],
                        double 分[4], double 夜半[4]);
int    逐日夜半黃道日度(double 起夜半度, int 相距日, double 相距度,
                        const double *行度率, double *出);
double 每日午中黃道積度(double 二至加時黃道日度, double 午中黃道日度);
double 入十二次時刻(double 入次積度, double 晨前夜半日度, double 日行定度, char *辰刻);
double 月離赤道正交宿度(int 年, 勘 k, const char **宿, double *宿度,
                        const char **正, int *在初, double *距差);
double 定朔弦望加時白道月度(double 月離赤道正交積度, double 加時赤道月度,
                            double 定限度, double *定差, const char **名, double *限);
double 轉定度於(double 入轉日);
double 夜半月度(double 日下分, double 入轉日, double 加時定積度);
double 晨昏月度(double 晨昏分, double 夜半入轉日, double 夜半定積度);
int    逐日晨昏白道宿次(double 起晨昏度, int 相距日, double 相距度,
                        double 起入轉日, double *出);
double 諸段初日夜半定星(double 初行率, double 加時分, double 加時定星, int 退);
typedef struct { const char *方; double 載, 算, 差; } 小計位;
int    赤道宿度_小計校(小計位 出[4]);

typedef struct { int 月, 無中氣, 含中氣; double 定朔; } 閏位;
int 置閏(int 年, 勘 k, int n, 閏位 *出);   /* 出须容 n-1；返所出之数 */
typedef struct { int 月, 閏; double 定朔; } 月朔;
int 年内月朔(int 年, 勘 k, 月朔 出[13]);  /* 正月至下一正月前，返回月数 */

typedef struct { const char *宿; double 積; } 宿積位;
typedef struct { const char *宿; double 推, 載, 差; } 異校位;
int    四正赤道宿積度(int 年, 勘 k, 宿積位 出[28]);
int    推黃道宿度(int 年, 勘 k, 宿積位 出[28]);
int    黃道宿度_異表校(int 年, 勘 k, 異校位 出[28]);
double 每日午中黃道日度(double 晨前夜半黃道日度, double 行定度);

void 定朔弦望夜半晨昏入轉(double 經朔入轉, double 加減差, double 日下分,
                          double 晨分, double 昏分,
                          double *加時, double *夜半, double *晨轉, double *昏轉);

typedef struct { const char *宿; double 積, 限; const char *交名; } 交積位;
typedef struct { const char *宿; double 定積, 宿度; } 白道位;
double 定朔弦望加時赤道月度(double 黃道月行定積度, int 年, 勘 k,
                            const char **宿, double *宿度);
int    正交後赤道宿積度(int 年, 勘 k, 交積位 出[28]);
int    每交白道積度及宿次(int 年, 勘 k, 白道位 出[28]);

typedef struct { int 序; double 定積; const char *日宿; double 日度;
                 const char *月宿; double 月度; } 日月位;
int 定朔弦望加時日月度(int 年, 勘 k, int n, 日月位 *出);

void   定朔望夜半入交(double 入交汎日, double 經朔望小餘, int 大月,
                      double *夜半, double *次);
typedef struct { double 分; int 更, 點; } 更點位;
int    月食入更點(double 晨分, const double *諸分, int n, 更點位 *出);
double 食甚宿次(double 食甚入盈縮歷定度, int 盈否, int 年, int 望, 勘 k,
                const char **宿, double *度);
double 帶食既(double 食甚分, double 日出入分, double 既内分, double 既外分);

typedef struct { const char *段; double 定星; const char *宿; double 度; } 定星位;
typedef struct { const char *段; int 月數; double 入月; } 月日位;
int 平合諸段加時定星(const char *星, int 年, 勘 k, 定星位 *出);
int 平合諸段所在月日(const char *星, int 年, 勘 k, 月日位 *出);
int 每日星行宿次(const char *星, int 段序, double 初日夜半定星,
                 const char **宿出, double *度出, int 上限);

typedef struct { const char *段; double 積日, 積度, 初行率, 限度; } 段積位;
int 諸段(const char *星, int 年, 勘 k, 段積位 *出, double *末積日, double *末積度);

typedef struct { int 序; double 加分, 積; } 立成位;
int    立成(三次差 三, int n, double 步, double 号, 立成位 *出);
double 立成_验(三次差 三, int n, double 步, double 号);
double 盈縮差_又術(double 入歷分, int *盈否);
double 遲疾差_又術(double 入轉分, int *疾否);
double 五星盈縮差_又術(const char *星, double 入歷度, int *盈否);

int 徑求合伏定日(const char *星, double 夜半黃道日度, double 星夜半黃道宿次,
                 double 太陽行分, double 星行分, int 退合,
                 double 次日日度, double 次日星宿次);
