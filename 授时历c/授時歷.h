/* 授時歷 · 歷經七章 —— 依《元史·曆志》原文直译（C 版）
 *   出处：藏经阁/房/礼部/元史.md
 *
 * 【三代同物】
 *   py 版（观星台/望天/授时历py/）、cpp 版（授时历cpp/）、本 C 版，三者互为靶。
 *   三版皆同一作者所写，**非严格意义之独立三代**：对原文之理解错会随之而来。
 *   然三者语言约束迥异（C 无 vector/string/引用/默认参数/namespace），
 *   逼令重组一遍，故**藏在语言习惯里的错更易挤出**。
 *
 * 【骨必中文】标识符即原文之名。C99 起 UCN 标识符入标准，
 *   clang/gcc 直书汉字亦可（-std=c99 -Wall -Wextra -pedantic 无警）。
 *
 * 【零依赖】只用 stdio/stdlib/string/math。
 */
#ifndef 授時歷_H
#define 授時歷_H

/* ── 步氣朔第一（元史:23339-23355）── */
#define 日周   10000
#define 紀法   60
#define 曆元   1281              /* 至元十八年歲次辛巳為元 */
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
extern const double 週天度, 半歲周, 半歲周度, 象限;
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
typedef struct { long 周天分; int 消長每; } 勘;   /* 消長每 ＝ 0 谓不用消長 */
extern const 勘 原文, 新勘, 無消長;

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
double 遲疾限下行度(double 轉定度值);
double 入定限行度(double 轉定度值);

typedef struct {
    double 經, 定, 盈縮, 遲疾, 行度, 改正;
    int    盈否, 疾否;
} 朔位;
int    定朔(int 年, 勘 k, int n, 朔位 *出);      /* 返回所出之数 */

#endif
