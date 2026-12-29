#include "授時歷.h"
#include <math.h>
#include <stdio.h>
#include <string.h>

#define 歲實_ 3652428.4984
#define 朔實_ 295305.89
#define 歲差_ 161.05
#define 轉終分_ 275545.57
#define 交終分_ 272122.24
const double 歲實 = 歲實_;  /* 原文 3652425（long）→ 今修 3652428.4984（double） */
const double 朔實 = 朔實_, 氣策 = 歲實_ / 24, 弦策 = 朔實_ / 4;  /* 原文 295305.93, 152184.375, 73826.4825 → 今修 朔實 295305.89，氣策·弦策由歲實·朔實算 */
const double 氣應 = 550732.5, 閏應 = 202073.7;  /* 原文 550600L, 201850L → 今修 550732.5, 202073.7（double） */
const long   旬周 = 600000L;
const double 土王策 = 歲實_ / 120;  /* 原文 30436.875 → 今修 由歲實算 */
const double 歲差 = 歲差_;  /* 原文 150 → 今修 161.05；周天与歲實反向消長，式同原文 */
const double 周天分 = 歲實_ + 歲差_;  /* 原文 3652575L → 今修 由歲實·歲差算（double） */
const double 周天度 = 365.2575, 半歲周 = 歲實_ / 2;  /* 半歲周 原文 1826212.5 → 今修 由歲實算 */
const double 半歲周日 = 歲實_ / (2 * 日周), 象限 = 91.314375;  /* 半歲周日 原文 182.621250 → 今修 由歲實算 */
const double 盈初縮末限 = 889092.25, 縮初盈末限 = 歲實_ / 2 - 889092.25;  /* 縮初盈末限 原文 937120.25 → 今修 由半歲周算 */
const 三次差 盈 = {29.45, 23370.0, 4876540.0};  /* 原文 31, 24600, 5133200 → 今修 ×0.95 */
const 三次差 縮 = {25.65, 20995.0, 4627070.0};  /* 原文 27, 22100, 4870600 → 今修 ×0.95 */
const double 轉終分 = 轉終分_, 轉中 = 轉終分_ / 2, 轉應 = 130319.5, 轉差 = 19759.93;  /* 原文 275546, 137773, 131904 → 今修 275545.57，轉中由轉終分算，轉應 130319.5 */
const double 月平行 = 13.368750;
const 三次差 遲疾 = {320.45, 27706.6, 10954460.0};  /* 原文 325, 28100, 11110000 → 今修 ×0.986 */
const double 每限消長 = 0.0162;  /* 原文 每限一分 → 今修 每限 0.0162 分（合百年 0.081 分） */
static const long 消長限年 = 20;  /* 原文 每百年一限 → 今修 每二十年一限 */
const double 限數 = 12.20;
const double 限分 = 10000.0 / 12.20;
const double 太陽每限行 = 1.0 / 12.20;

/* 〔本观：原表省零，入轉日二、十八、二十四讀作 14.4029、12.8062、14.3046，皆合表中轉積度之差；十二日原作「十二(四六六)」，係「一四九六」之訛，據積差正為 12.1496〕 */
const double 轉定度[28] = {
    14.6764, 14.5573, 14.4029, 14.2130, 13.9877, 13.7271, 13.4446,
    13.2353, 12.9475, 12.6948, 12.4777, 12.2960, 12.1496, 12.0462,
    12.0858, 12.2122, 12.3752, 12.5730, 12.8062, 13.0753, 13.3377,
    13.5712, 13.8511, 14.0955, 14.3046, 14.4782, 14.6163, 14.7154
};
const 勘 原文   = {3652575L, 100,  100};
const 勘 新勘   = {3652566L, 1000, 1000};
const 勘 無消長 = {3652575L, 0,    0};
const 勘 分向   = {3652575L, 100,  1000};

static const char *干[10] = {"甲","乙","丙","丁","戊","己","庚","辛","壬","癸"};
static const char *支[12] = {"子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥"};

const double 北極出地 = 40.95, 冬至去極 = 115.2173, 夏至去極 = 67.4113;
const double 冬至晝 = 3815.92, 夏至晝 = 6184.08;
const double 昏明 = 250, 恒星日度 = 366.2575, 半日周 = 5000.0;
const double 半恒星日度 = 183.128750, 半周天 = 182.628750;

const double 交終分 = 交終分_, 交中分 = 136061.12;
const double 交差 = 朔實_ - 交終分_, 交望 = 朔實_ / 2, 交應 = 260411.56;  /* 原文 23183.69, 147652.965, 260187.86 → 今修 交差·交望由朔實算，交應 260411.56 */
const double 交終度 = 363.7934, 交中度 = 181.8967;
const double 正交 = 357.64, 中交 = 188.05;
const double 日食陽歷限 = 6.0, 日食陽歷定法 = 60;
const double 日食陰歷限 = 8.0, 日食陰歷定法 = 80;
const double 月食限 = 13.05, 月食定法 = 87;
const double 後準 = 15.5, 前準 = 166.3968;
const double 交終日 = 272122.24 / 10000.0;

const double 月閏_載 = 9063.82;

const double 沒限 = 16 * 日周 - 歲實_ / 24;  /* 原文 7815.625 → 今修 由氣策算 */
const double 氣盈 = 歲實_ / 24 - 15 * 日周;  /* 原文 2184.375 → 今修 由氣策算 */
const double 朔虚 = 30 * 日周 - 朔實_;  /* 原文 4694.07 → 今修 由朔實算 */
const double 周應 = 3153147.4;  /* 原文 3151075L → 今修 3153147.4（double） */
const double 半象 = 91.314375 / 2;

int 消長每於(int 年, 勘 k) { return 年 > 曆元 ? k.消長每下 : k.消長每; }

long 距算(int 年) {
    return 年 > 曆元 ? (long)(年 - 曆元) : (long)(曆元 - 年);
}

double 中積(int 年, 勘 k) {
    long n = 距算(年);
    double v = 每限消長 * (double)(n / 消長限年);  /* 原文 v＝⌊n/每⌋ 分 → 今修 v＝0.0162·⌊n/20⌋ 分；勘檔不再分档 */
    (void)k;
    return (double)n * (年 < 曆元 ? 歲實 + v : 歲實 - v);
}

void 干支(long n, char *出) {
    n = ((n % 60) + 60) % 60;
    sprintf(出, "%s%s", 干[n % 10], 支[n % 12]);
}

double 定限行度(double 轉定度值, int 以分) {
    double v = (轉定度值 - 1.0) / 限數;
    return 以分 ? v * 100.0 : v;
}
double 朔弦望限行度(double 入轉分) {
    double 轉 = fmod(入轉分, 轉終分);
    if (轉 < 0) 轉 += 轉終分;
    const double 歷 = fmod(轉, 轉中), 平行 = 1.0962;
    if (歷 >= 81 * 820 && 歷 < 86 * 820) return 平行;
    const int 初 = 歷 < 81 * 820;
    const double 限 = (初 ? 歷 : 轉中 - 歷) / 820.0;
    const double 損益 = (遲疾.定差 - 遲疾.平差 * (2 * 限 + 1)
        - 遲疾.立差 * (3 * 限 * (限 + 1) + 1)) / 1e8;
    return ((轉 < 轉中) == 初) ? 平行 + 損益 : 平行 - 損益;
}
double 遲疾限下行度(double 轉定度值) { return 定限行度(轉定度值, 0); }
double 入定限行度(double 轉定度值)   { return 定限行度(轉定度值, 1); }

static double _插(const double *表, int n, double x) {
    int i;
    if (x <= 0) return 表[0];
    i = (int)x;
    if (i >= n - 1) return 表[n - 1];
    return 表[i] + (x - (double)i) * (表[i + 1] - 表[i]);
}
static double _反插(const double *表, int n, double y) {
    int i = 0, lo = 0, hi = n - 1, mid;
    double d;
    while (lo <= hi) { mid = (lo + hi) / 2;
        if (表[mid] <= y) { i = mid; lo = mid + 1; } else hi = mid - 1; }
    if (i > n - 2) i = n - 2;
    d = 表[i + 1] - 表[i];
    return (double)i + (d != 0 ? (y - 表[i]) / d : 0);
}
double 赤道積度轉黃道(double A) {
    int q; double r, l;
    A = fmod(A, 周天度); if (A < 0) A += 周天度;
    q = (int)(A / 象限); r = A - q * 象限;
    l = (q % 2 == 0) ? _反插(赤道積度, 赤道積度數, r) : _插(赤道積度, 赤道積度數, r);
    return fmod(q * 象限 + l, 周天度);
}
double 宿周天(void) {
    int i; double s = 0;
    for (i = 0; i < 宿數; ++i) s += 黃道宿度[i].度;
    return s;
}
void 命宿(double 积, char *出) {
    double 周 = 宿周天(), s = 0; int i;
    积 = fmod(积, 周); if (积 < 0) 积 += 周;
    for (i = 0; i < 宿數; ++i) {
        if (积 < s + 黃道宿度[i].度) {
            sprintf(出, "%s%.2f度", 黃道宿度[i].名, 积 - s); return;
        }
        s += 黃道宿度[i].度;
    }
    sprintf(出, "%.2f度", 积);
}

double 入限(double 黃道積度, int *外) {
    double L = fmod(黃道積度, 周天度), d;
    if (L < 0) L += 周天度;
    d = fmod(L, 半歲周日);
    *外 = !(象限 < L && L < 周天度 - 象限);
    return (d <= 象限) ? d : (半歲周日 - d);
}
double 半晝分(double 入盈縮歷定度, int 盈否) {
    return 半晝夜分(盈否 ? 入盈縮歷定度 : 半歲周日 + 入盈縮歷定度);
}
int 差之加減(int 盈否, double 定度, int 陰, int 前, int 南北, int 中前) {
    int 甲;
    if (南北) 甲 = (盈否 && 定度 <= 象限) || (!盈否 && 定度 > 象限);
    else      甲 = (盈否 && 中前) || (!盈否 && !中前);
    if (甲) return 前 ? (陰 ? -1 : 1) : (陰 ? 1 : -1);
    return 前 ? (陰 ? 1 : -1) : (陰 ? -1 : 1);
}
int 交食(int 年, 勘 k, int n, 交位 *出) {
    朔位 朔[64]; int 日0, i, w, 个 = 0;
    double 分0, 閏餘, 交歷0, 盈歷0, 轉歷0; double 积;
    if (n > 64) n = 64;
    定朔(年, k, n, 朔);
    天正經朔(年, k, &日0, &分0, &閏餘, &积);
    交歷0 = 入交(积, 閏餘, 年);
    盈歷0 = 入盈縮(閏餘);
    轉歷0 = 入轉(积, 閏餘, 年);
    for (i = 0; i < n; ++i) for (w = 0; w < 2; ++w) {
        int 望 = (w == 1), 盈否, 疾否, 盈否2, 定日, 陰, 前;
        double 步 = 望 ? 交望 : 0.0, 弦步 = 望 ? 弦策 * 2 : 0.0;
        double 交汎, 經总, 盈歷, 轉歷, s, cc, 行度, 改正, 定总, 定分;
        double 距午, 甚分, 歷, s2, 定度, 交定, 去;
        const char *位; 交位 *r = &出[个];
        交汎 = fmod(交歷0 + i * 朔實 + 步, 交終分); if (交汎 < 0) 交汎 += 交終分;
        經总 = 朔[i].經 + 弦步;
        盈歷 = 盈歷0 + i * 朔實 + 弦步;
        轉歷 = fmod(轉歷0 + i * 朔實 + 弦步, 轉終分);
        s  = 盈縮差(盈歷, &盈否);
        cc = 遲疾差(轉歷, &疾否, &行度);
        改正 = ((盈否 ? s : -s) + (疾否 ? -cc : cc)) * 820.0 / 朔弦望限行度(轉歷);
        定总 = 經总 + 改正;
        定日 = (int)(定总 / 日周) % 60;
        定分 = fmod(定总, (double)日周);
        甚分 = 食甚定分(定分, 望, &距午, &位);
        歷 = fmod(盈歷 + 改正 + (甚分 - 定分), 2 * 半歲周); if (歷 < 0) 歷 += 2 * 半歲周;
        s2 = 盈縮差(歷, &盈否2);
        定度 = fmod(歷 / 日周, 半歲周日) + (盈否2 ? s2 : -s2);
        定度 = fmod(定度, 半歲周日); if (定度 < 0) 定度 += 半歲周日;
        交定 = 交定度(交汎, s, 盈否);
        memset(r, 0, sizeof *r);
        r->月 = i + 1; r->望 = 望; r->日 = 定日; r->定分 = 定分; r->甚分 = 甚分;
        r->交定 = 交定; r->行度 = 行度; r->定度 = 定度; r->所起 = "";
        if (望) {
            const char *前後; 去 = 月食去交(交定, &陰, &前後);
            r->去交 = 去; r->陰 = 陰; r->前 = (strcmp(前後, "前") == 0);
            r->食分 = (strcmp(前後, "—") != 0) ? 食分(去, 陰, 1) : 0.0;
            if (r->食分 > 0) {
                五限位 f = 月食五限(r->食分, 行度, 甚分);
                r->初虧 = f.初虧; r->復圓 = f.復圓; r->定用 = f.定用; r->既 = f.既;
                r->所起 = 食所起(r->食分, 陰, 1);
            }
        } else {
            double 半晝v = 半晝分(定度, 盈否2), nb, ew, 正交限, 中交限;
            int nb号, ew号, σn, σe, 陰0, 前0;
            nb = 南北差(定度, 距午, 半晝v, &nb号);
            ew = 東西差(定度, 距午, &ew号);
            日食去交(交定, 正交, 中交, &陰0, &前0);
            { int 中前 = (strcmp(位, "中前") == 0);
              σn = 差之加減(盈否2, 定度, 陰0, 前0, 1, 中前) * nb号;
              σe = 差之加減(盈否2, 定度, 陰0, 前0, 0, 中前) * ew号; }
            正交限 = 正交 + σn * nb + σe * ew;
            中交限 = 中交 + σn * nb + σe * ew;
            去 = 日食去交(交定, 正交限, 中交限, &陰, &前);
            r->去交 = 去; r->陰 = 陰; r->前 = 前;
            r->食分 = 食分(去, 陰, 0);
            if (r->食分 > 0) {
                double 用 = 定用分(r->食分, 行度, 0);
                r->定用 = 用; r->初虧 = 甚分 - 用; r->復圓 = 甚分 + 用; r->既 = 0;
                r->所起 = 食所起(r->食分, 陰, 0);
            }
        }
        ++个;
    }
    return 个;
}
static int 前遲(const char *星, const char *名) {
    if (!strcmp(星,"木") || !strcmp(星,"火")) return !strcmp(名,"晨遲末");
    if (!strcmp(星,"土")) return !strcmp(名,"晨遲");
    if (!strcmp(星,"金")) return !strcmp(名,"夕遲末");
    return !strcmp(名,"夕遲");
}
static int 後遲(const char *星, const char *名) {
    if (!strcmp(星,"木") || !strcmp(星,"火")) return !strcmp(名,"夕遲初");
    if (!strcmp(星,"土")) return !strcmp(名,"夕遲");
    if (!strcmp(星,"金")) return !strcmp(名,"晨遲初");
    return !strcmp(名,"晨遲");
}
double 太陽盈縮積(double 定積日, int *盈否) { return 盈縮差(定積日 * 日周, 盈否); }
double 太陽行度(double 入歷分) {
    int a, b; double h = 100.0, va = 盈縮差(入歷分 - h, &a), vb = 盈縮差(入歷分 + h, &b);
    double sa = a ? va : -va, sb = b ? vb : -vb;
    return 1.0 + (sb - sa) / (2 * h / 日周);
}
double 月閏(void) { return ((double)歲實 - 12 * 朔實) / 12; }
int 逐候(int 年, 勘 k, 候位 *出) {
    double 候策 = 氣策 / 3, 总; int 日0, i, j, 个 = 0; double 分0;
    天正冬至(年, k, &日0, &分0);
    总 = (double)日0 * 日周 + 分0;
    for (i = 0; i < 候數; ++i) for (j = 0; j < 3; ++j) {
        出[个].氣 = 七十二候[i].氣; 出[个].序 = j; 出[个].候 = 七十二候[i].候[j];
        出[个].日 = (int)(总 / 日周) % 紀法; 出[个].分 = fmod(总, (double)日周);
        ++个; 总 += 候策;
    }
    return 个;
}

const char *命宿於(double 积, const 宿位 *表, int n,
                   const char *起宿, double 起度, double *度出) {
    double 周 = 0, 基 = 0, t = 0, v;
    int i;
    for (i = 0; i < n; ++i) 周 += 表[i].度;
    if (起宿) {
        for (i = 0; i < n; ++i) {
            if (strcmp(表[i].名, 起宿) == 0) { 基 = t + 起度; break; }
            t += 表[i].度;
        }
    }
    v = fmod(基 + 积, 周); if (v < 0) v += 周;
    t = 0;
    for (i = 0; i < n; ++i) {
        if (t <= v && v < t + 表[i].度) { *度出 = v - t; return 表[i].名; }
        t += 表[i].度;
    }
    *度出 = v; return 表[0].名;
}

double 周天分於(int 年, 勘 k) {
    long n = 距算(年);
    double v = 每限消長 * (double)(n / 消長限年);
    (void)k;
    return 年 < 曆元 ? 周天分 - v : 周天分 + v;  /* 与歲實反向消長，同原文 */
}

double 黃赤道差(int 年, 勘 k) {
    const char *s; double 赤宿度;
    冬至赤道日度(年, k, &s, &赤宿度);
    return 赤宿度 - 赤道積度轉黃道(赤宿度);
}

double 四正定象度(int 年, 勘 k) {
    return 象限 + (黃赤道差(年, k) - 黃赤道差(年 + 1, k)) / 4;
}

double 黃道積度於(const char *宿, double 度) {
    double s = 0; int i;
    for (i = 0; i < 宿數; ++i) {
        if (strcmp(黃道宿度[i].名, 宿) == 0) return s + 度;
        s += 黃道宿度[i].度;
    }
    return 度;
}

double 轉定度於(double 入轉日) {
    int i = (int)入轉日;
    if (i < 0) i = 0;
    if (i > 27) i = 27;
    return 轉定度[i];
}

int 赤道宿度_小計校(小計位 出[4]) {
    int i, j; double 算;
    for (i = 0; i < 4; ++i) {
        算 = 0;
        for (j = 0; j < 7; ++j) 算 += 赤道宿度[i * 7 + j].度;
        出[i].方 = 赤道四方小計[i].方;
        出[i].載 = 赤道四方小計[i].載;
        出[i].算 = 算;
        出[i].差 = 算 - 赤道四方小計[i].載;
    }
    return 4;
}

// 元史:23118 取辰集時刻所在之日以為定朔。元史:23739 内無中氣者為閏月。
// 朔日整日属新月。比较两朔之间的历日，保留原时分供查算，跨甲子不折回。
// 月序仍从天正經朔起。元史:23413、23429 处暑在七月，冬至在十一月。
// 按冬至起数中气来定月名，不能把第一朔一律当作十一月。
int 置閏(int 年, 勘 k, int n, 閏位 *出) {
    朔位 朔[64]; double 氣[130], 总; int 朔日, i, j, c, m = 0;
    double 朔分, 閏餘; double 积;
    if (n < 2) return 0;
    if (n > 64) n = 64;
    定朔(年, k, n, 朔);
    /* 經朔加閏餘得冬至，跨甲子亦不折回。 */
    天正經朔(年, k, &朔日, &朔分, &閏餘, &积);
    总 = (double)朔日 * 日周 + 朔分 + 閏餘;
    for (i = 0; i < 2 * n + 2 && i < 130; ++i) { 氣[i] = 总; 总 += 氣策; }
    for (i = 0; i + 1 < n; ++i) {
        c = 0;
        for (j = 0; j < 2 * n + 2 && j < 130; j += 2)
            if (floor(朔[i].定 / 日周) <= floor(氣[j] / 日周) && floor(氣[j] / 日周) < floor(朔[i + 1].定 / 日周)) ++c;
        出[m].月 = i + 1; 出[m].無中氣 = (c == 0);
        出[m].定朔 = 朔[i].定; 出[m].含中氣 = c; ++m;
    }
    return m;
}

// 冬至、大寒、雨水依次定十一月、十二月、正月。
int 年内月朔(int 年, 勘 k, 月朔 出[13]) {
    閏位 月列[17];
    int 数 = 置閏(年, k, 18, 月列), 日, 月数 = 0;
    double 分, 閏餘; double 积;
    天正經朔(年, k, &日, &分, &閏餘, &积);
    double 冬至日 = floor((日 * 日周 + 分 + 閏餘) / 日周);
    int 中氣數 = 冬至日 < floor(月列[0].定朔 / 日周);
    for (int 序 = 0; 序 < 数; ++序) {
        中氣數 += 月列[序].含中氣;
        if (中氣數 >= 15) break;
        if (中氣數 < 3) continue;
        if (月数 >= 13) return -1;
        出[月数++] = (月朔){中氣數 - 2, 月列[序].無中氣, 月列[序].定朔};
    }
    return 月数;
}

int 黃道宿度_異表校(int 年, 勘 k, 異校位 出[28]) {
    宿積位 推[28]; int i, j;
    推黃道宿度(年, k, 推);
    for (i = 0; i < 宿數; ++i) {
        double p = 0;
        for (j = 0; j < 28; ++j) if (strcmp(推[j].宿, 黃道宿度[i].名) == 0) { p = 推[j].積; break; }
        出[i].宿 = 黃道宿度[i].名; 出[i].推 = p;
        出[i].載 = 黃道宿度[i].度; 出[i].差 = p - 黃道宿度[i].度;
    }
    return 宿數;
}

double 帶食既(double 食甚分, double 日出入分, double 既内分, double 既外分) {
    double 差 = fabs(食甚分 - 日出入分), v;
    if (既外分 <= 0) return 0.0;
    v = (既内分 - 差) * 10.0 / 既外分;
    if (v > 10.0) return 0.0;
    return (10.0 - v) > 0 ? (10.0 - v) : 0.0;
}

int 立成(三次差 三, int n, double 步, double 号, 立成位 *出) {
    double h = 步, 加分立差, 平立合差, 加分, 積 = 0;
    int i;
    加分立差 = 号 * 三.立差 * 6 * h * h * h;
    平立合差 = 号 * (三.平差 * 2 * h * h + 三.立差 * 6 * h * h * h);
    加分 = 三.定差 * h + 号 * (三.平差 * h * h + 三.立差 * h * h * h);
    for (i = 0; i <= n; ++i) {
        出[i].序 = i; 出[i].加分 = 加分; 出[i].積 = 積;
        積 += 加分; 加分 += 平立合差; 平立合差 += 加分立差;
    }
    return n + 1;
}

double 立成_验(三次差 三, int n, double 步, double 号) {
    立成位 t[256]; double mx = 0, x, f; int i;
    if (n > 254) n = 254;
    立成(三, n, 步, 号, t);
    for (i = 0; i <= n; ++i) {
        x = i * 步;
        f = (三.定差 + 号 * (三.立差 * x + 三.平差) * x) * x;
        if (fabs(t[i].積 - f) > mx) mx = fabs(t[i].積 - f);
    }
    return mx;
}

static double 取模(double a, double b) {  /* 原文 整數 % → 今修 浮點取模，同 py 之 % */
    double m = fmod(a, b);
    if (m != 0) { if ((b < 0) != (m < 0)) m += b; }
    else m = copysign(0.0, b);
    return m;
}
static double 整除(double a, double b) {  /* 原文 整數 / → 今修 浮點下取整除，同 py 之 // */
    double m = fmod(a, b), d = (a - m) / b, f;
    if (m != 0 && ((b < 0) != (m < 0))) d -= 1.0;
    if (d != 0) { f = floor(d); if (d - f > 0.5) f += 1.0; }
    else f = copysign(0.0, a / b);
    return f;
}

void 天正冬至(int 年, 勘 k, int *日, double *分) {
    double 积 = 中積(年, k), 余;
    if (年 <= 曆元) {
        余 = 取模(旬周 - 取模(积 - 氣應, 旬周), 旬周);
    } else {
        余 = 取模(积 + 氣應, 旬周);
    }

    *日 = (int)整除(余, 日周);  /* 原文 整數除 → 今修 同 py int(余 // 日周)、余 % 日周 */
    *分 = 取模(余, 日周);
}

int 次氣(int 年, 勘 k, int n, int *日出, double *分出) {
    int 日, i; double 分, 总;
    天正冬至(年, k, &日, &分);

    总 = (double)日 * 日周 + 分;
    for (i = 0; i < n; ++i) {
        日出[i] = (int)fmod(floor(总 / 日周), (double)紀法);
        分出[i] = fmod(总, (double)日周);

        总 += 氣策;
    }
    return n;
}

void 天正經朔(int 年, 勘 k, int *日, double *分, double *閏餘, double *积) {  /* 原文 long *积 → 今修 double *积 */
    double 余, 冬, 通積, 閏積;
    *积 = 中積(年, k);

    if (年 <= 曆元) {
        *閏餘 = 取模(朔實 - 取模(*积 - 閏應, 朔實), 朔實);

        冬 = 取模(旬周 - 取模(*积 - 氣應, 旬周), 旬周);  /* 原文 整數取模 → 今修 浮點，同 py */
        余 = 取模(冬 - *閏餘, 旬周);

    } else {
        通積 = *积 + 氣應;
        閏積 = *积 + 閏應;
        *閏餘 = 取模(閏積, 朔實);

        余 = 取模(通積 - *閏餘, 旬周);
    }

    *日 = (int)整除(余, 日周);
    *分 = 取模(余, 日周);
}

int 沒日(double 氣日, double 氣分, double *出) {
    if (氣分 < 沒限) return 0;

    *出 = 氣日 + (氣策 - 氣分 * 15) / 氣盈;
    return 1;
}

int 滅日(double 經朔日, double 朔分, double *出) {
    if (朔分 > 朔虚) return 0;

    *出 = 經朔日 + 朔分 * 30 / 朔虚;
    return 1;
}

int 五行用事(int 年, 勘 k, 用事位 *出) {
    static const struct { const char *名, *行; int i, 土; } 表[8] = {
        {"立春","木",3,0},{"立夏","火",9,0},{"立秋","金",15,0},{"立冬","水",21,0},
        {"大寒後土","土",2,1},{"穀雨後土","土",8,1},{"大暑後土","土",14,1},{"霜降後土","土",20,1}};
    int 日0, i; double 分0, 基, 总;
    天正冬至(年, k, &日0, &分0);
    基 = (double)日0 * 日周 + 分0;

    for (i = 0; i < 8; ++i) {
        总 = 基 + 氣策 * 表[i].i - (表[i].土 ? 土王策 : 0.0);
        出[i].名 = 表[i].名; 出[i].行 = 表[i].行;
        出[i].日 = (int)(总 / 日周) % 紀法; 出[i].分 = fmod(总, (double)日周);
    }
    return 8;
}
int 中氣去經朔(int 年, 勘 k, int n, double *出) {
    int 日, i; double 分, 閏餘, v; double 积;
    天正經朔(年, k, &日, &分, &閏餘, &积);

    v = 閏餘;
    for (i = 0; i < n; ++i) {
        出[i] = v / 日周;

        v = fmod(v + 月閏(), 朔實);
    }
    return n;
}

void 刻时(double 分, char *出) {
    double v = 分 * 12, 餘;

    int 辰數 = (int)(v / 辰法), 刻;

    const char *初正 = "正";
    餘 = v - (double)辰數 * 辰法;
    if (餘 >= 半辰法) { 辰數 += 1; 餘 -= 半辰法; 初正 = "初"; }

    刻 = (int)(餘 / 刻法 + 0.5);

    sprintf(出, "%s%s%d刻", 支[((辰數 % 12) + 12) % 12], 初正, 刻);
}

double 入盈縮(double 閏餘) { return 2 * 半歲周 - 閏餘; }

double 盈縮差(double 入歷分, int *盈否) {
    double 分 = fmod(入歷分, 2 * 半歲周), x, lim, L;
    三次差 p;
    if (分 < 0) 分 += 2 * 半歲周;
    *盈否 = (分 < 半歲周);

    x   = *盈否 ? 分 : 分 - 半歲周;
    lim = *盈否 ? 盈初縮末限 : 縮初盈末限;
    p   = (*盈否 == (x <= lim)) ? 盈 : 縮;
    L = (x <= lim ? x : 半歲周 - x) / 10000.0;

    return (p.定差 - (p.立差 * L + p.平差) * L) * L / 1e8;
}

double 盈縮差_又術(double 入歷分, int *盈否) {
    double 分 = fmod(入歷分, 2 * 半歲周), x, lim, L;
    三次差 p; 立成位 t[256]; int n;
    if (分 < 0) 分 += 2 * 半歲周;
    *盈否 = (分 < 半歲周);
    x = *盈否 ? 分 : 分 - 半歲周;
    lim = *盈否 ? 盈初縮末限 : 縮初盈末限;
    p = (*盈否 == (x <= lim)) ? 盈 : 縮;
    L = (x <= lim ? x : 半歲周 - x) / 日周;
    n = (int)L;
    if (n > 253) n = 253;
    立成(p, n + 2, 1.0, -1.0, t);
    return (t[n].積 + t[n].加分 * (L - n)) / 1e8;
}

double 冬至赤道日度(int 年, 勘 k, const char **宿, double *宿度) {
    double 积 = 中積(年, k), 周 = 周天分於(年, k), 余;  /* 原文 long → 今修 double，整數取模改浮點取模 */
    double 度;
    if (年 <= 曆元) 余 = 取模(周 - 取模(积 - 周應, 周), 周);
    else            余 = 取模(积 + 周應, 周);
    度 = 余 / 日周;
    *宿 = 命宿於(度, 赤道宿度, 宿數, "虚", 6.0, 宿度);
    return 度;
}

int 四正赤道日度(int 年, 勘 k, const char *名[4], const char *宿[4], double 度[4]) {
    static const char *正名[4] = {"冬至", "春正", "夏至", "秋正"};
    const char *s; double d, 冬;
    int i;
    冬 = 冬至赤道日度(年, k, &s, &d);

    for (i = 0; i < 4; ++i) {
        名[i] = 正名[i];
        宿[i] = 命宿於(冬 + i * 象限, 赤道宿度, 宿數, "虚", 6.0, &度[i]);
    }
    return 4;
}

int 四正赤道宿積度(int 年, 勘 k, 宿積位 出[28]) {
    const char *冬宿; double 冬宿度, s = 0; int i0 = 0, i, j;
    冬至赤道日度(年, k, &冬宿, &冬宿度);
    for (i = 0; i < 宿數; ++i) if (strcmp(赤道宿度[i].名, 冬宿) == 0) { i0 = i; break; }
    s = 赤道宿度[i0].度 - 冬宿度;

    for (i = 1; i <= 28; ++i) {
        j = (i0 + i) % 28;
        出[i-1].宿 = 赤道宿度[j].名; 出[i-1].積 = s;
        s += 赤道宿度[j].度;
    }
    return 28;
}

int 推黃道宿度(int 年, 勘 k, 宿積位 出[28]) {
    宿積位 積[28]; double 黃積[28], v; int i;
    四正赤道宿積度(年, k, 積);
    for (i = 0; i < 28; ++i) 黃積[i] = 赤道積度轉黃道(積[i].積);
    for (i = 0; i < 28; ++i) {
        v = fmod(黃積[(i + 1) % 28] - 黃積[i], 周天度);
        if (v < 0) v += 周天度;
        出[i].宿 = 積[i].宿; 出[i].積 = v;
    }
    return 28;
}

double 冬至加時黃道日度(int 年, 勘 k, const char **宿) {
    double 赤宿度;
    冬至赤道日度(年, k, 宿, &赤宿度);

    return 赤道積度轉黃道(赤宿度);
}

int 四正加時黃道日度(int 年, 勘 k, const char *名[4], const char *宿[4],
                     double 度[4], double *定象) {
    static const char *正名[4] = {"冬至", "春正", "夏至", "秋正"};
    const char *s; double 黃宿度, 基; int i;
    黃宿度 = 冬至加時黃道日度(年, k, &s);

    基 = 黃道積度於(s, 黃宿度);
    *定象 = 四正定象度(年, k);
    for (i = 0; i < 4; ++i) {
        名[i] = 正名[i];
        宿[i] = 命宿於(基 + i * *定象, 黃道宿度, 宿數, NULL, 0.0, &度[i]);
    }
    return 4;
}

int 四正晨前夜半日度(int 年, 勘 k, const char *名[4], double 日出[4],
                     double 分出[4], double 夜半出[4]) {
    const char *nm[4], *su[4]; double 度[4], 定象;
    int 氣日[24]; double 氣分[24];
    int i;
    四正加時黃道日度(年, k, nm, su, 度, &定象);
    次氣(年, k, 24, 氣日, 氣分);
    for (i = 0; i < 4; ++i) {
        double 總 = (double)氣日[i * 6] * 日周 + 氣分[i * 6], 定總, 日下分, 加時;
        名[i] = nm[i];

        if (i % 2 == 0) 定總 = 總;
        else {
            int 盈否; double 差 = 盈縮差(i * 6.0 * 氣策, &盈否);
            定總 = 盈否 ? 總 - 差 * 日周 : 總 + 差 * 日周;
        }
        日下分 = fmod(定總, (double)日周); if (日下分 < 0) 日下分 += 日周;

        加時 = 黃道積度於(su[i], 度[i]);
        日出[i]   = 定總 / 日周;
        分出[i]   = 日下分;
        夜半出[i] = 加時 - 日下分 * 太陽行度(fmod(定總, 2 * 半歲周)) / 日周;
    }
    return 4;
}

int 逐日夜半黃道日度(double 起夜半度, int 相距日, double 相距度,
                     const double *行度率, double *出) {
    double 累 = 0, 日差, 度 = 起夜半度;
    int k;
    if (相距日 <= 0) return 0;

    for (k = 0; k < 相距日; ++k) 累 += 行度率[k];
    日差 = (相距度 - 累) / 相距日;

    for (k = 0; k < 相距日; ++k) {
        出[k] = fmod(度, 周天度); if (出[k] < 0) 出[k] += 周天度;
        度 += 行度率[k] + 日差;
    }
    return 相距日;
}

double 每日午中黃道日度(double 晨前夜半黃道日度, double 行定度) {
    return 晨前夜半黃道日度 + 行定度 / 2.0;

}

double 每日午中黃道積度(double 二至加時黃道日度, double 午中黃道日度) {
    double v = fmod(午中黃道日度 - 二至加時黃道日度, 周天度);
    return v < 0 ? v + 周天度 : v;
}
double 黃道積度轉赤道(double L) {
    int q; double r, a;
    L = fmod(L, 周天度); if (L < 0) L += 周天度;
    q = (int)(L / 象限); r = L - q * 象限;

    a = (q % 2 == 0) ? _插(赤道積度, 赤道積度數, r) : _反插(赤道積度, 赤道積度數, r);

    return fmod(q * 象限 + a, 周天度);
}

double 入十二次時刻(double 入次積度, double 晨前夜半日度, double 日行定度, char *辰刻) {
    double 分 = (入次積度 - 晨前夜半日度) * 日周 / 日行定度;
    刻时(分, 辰刻);
    return 分;
}

double 入轉(double 积, double 閏餘, int 年) {
    double v;
    if (年 <= 曆元) {
        v = fmod((double)积 + 閏餘 - 轉應, 轉終分);
        if (v < 0) v += 轉終分;
        v = fmod(轉終分 - v, 轉終分);
    } else {
        v = fmod((double)积 + 轉應 - 閏餘, 轉終分);
    }
    if (v < 0) v += 轉終分;
    return v;
}

double 遲疾差(double 入轉分, int *疾否, double *行度) {
    double 转 = fmod(入轉分, 轉終分), 歷, L, Lx;
    int i;
    if (转 < 0) 转 += 轉終分;
    *疾否 = (转 < 轉中);
    歷 = *疾否 ? 转 : 转 - 轉中;

    L  = 歷 / 日周 * 限數;
    Lx = (L <= 初限) ? L : (中限 - L);
    i = (int)(转 / 日周);
    if (i < 0) i = 0;
    if (i > 27) i = 27;
    *行度 = 轉定度[i];
    return (遲疾.定差 - (遲疾.立差 * Lx + 遲疾.平差) * Lx) * Lx / 1e8;
}

double 遲疾差_又術(double 入轉分, int *疾否) {
    double 转 = fmod(入轉分, 轉終分), 歷, L, Lx;
    立成位 t[256]; int n;
    if (转 < 0) 转 += 轉終分;
    *疾否 = (转 < 轉中);
    歷 = *疾否 ? 转 : 转 - 轉中;
    L = 歷 / 日周 * 限數;
    Lx = (L <= 初限) ? L : (中限 - L);
    n = (int)Lx;
    if (n > 253) n = 253;
    立成(遲疾, n + 2, 1.0, -1.0, t);
    return (t[n].積 + t[n].加分 * (Lx - n)) / 1e8;
}

int 定朔(int 年, 勘 k, int n, 朔位 *出) {
    int 日, i, 盈否, 疾否;
    double 分, 閏餘, 盈歷, 轉歷, 經总, s, c, 行度, sv, cv, 改正;
    double 积;
    天正經朔(年, k, &日, &分, &閏餘, &积);
    盈歷 = 入盈縮(閏餘);
    轉歷 = 入轉(积, 閏餘, 年);
    經总 = (double)日 * 日周 + 分;
    for (i = 0; i < n; ++i) {
        s = 盈縮差(盈歷, &盈否);
        c = 遲疾差(轉歷, &疾否, &行度);

        sv = 盈否 ?  s : -s;
        cv = 疾否 ? -c :  c;

        改正 = (sv + cv) * 820.0 / 朔弦望限行度(轉歷);

        出[i].經 = 經总;  出[i].定 = 經总 + 改正;
        出[i].盈縮 = s;   出[i].盈否 = 盈否;
        出[i].遲疾 = c;   出[i].疾否 = 疾否;
        出[i].行度 = 行度; 出[i].改正 = 改正;
        經总 += 朔實; 盈歷 += 朔實;
        轉歷 = fmod(轉歷 + 朔實, 轉終分);
    }
    return n;
}

int 定朔弦望加時日月度(int 年, 勘 k, int n, 日月位 *出) {
    朔位 朔[64]; const char *冬宿; double 黃宿度, 基, 閏餘, 盈歷, 分0; 
    double 积; int 日0, i, 盈否;
    if (n > 64) n = 64;
    黃宿度 = 冬至加時黃道日度(年, k, &冬宿);
    基 = 黃道積度於(冬宿, 黃宿度);
    天正經朔(年, k, &日0, &分0, &閏餘, &积);
    盈歷 = 入盈縮(閏餘);
    定朔(年, k, n, 朔);
    for (i = 0; i < n; ++i) {
        double 入歷 = 盈歷 + 朔[i].改正, 中積, 定積, v, d;
        double 差 = 盈縮差(入歷, &盈否);
        中積 = fmod(入歷, 2 * 半歲周); if (中積 < 0) 中積 += 2 * 半歲周;
        定積 = 中積 / 日周 + (盈否 ? 差 : -差);
        v = fmod(基 + 定積, 周天度); if (v < 0) v += 周天度;
        出[i].序 = i; 出[i].定積 = 定積;
        出[i].日宿 = 命宿於(v, 黃道宿度, 宿數, NULL, 0.0, &d); 出[i].日度 = d;
        出[i].月宿 = 出[i].日宿; 出[i].月度 = d;
        盈歷 += 朔實;
    }
    return n;
}

double 定朔弦望加時赤道月度(double 黃道月行定積度, int 年, 勘 k,
                            const char **宿, double *宿度) {
    double 赤定積 = 黃道積度轉赤道(黃道月行定積度), 冬赤, d;
    const char *s;
    冬赤 = 冬至赤道日度(年, k, &s, &d);
    *宿 = 命宿於(冬赤 + 赤定積, 赤道宿度, 宿數, "虚", 6.0, 宿度);
    return 赤定積;
}

void 朔後平交(double 积, double 閏餘, int 年, double *平交日, double *平交入轉) {
    double 交汎 = 入交(积, 閏餘, 年);
    *平交日 = (交終分 - 交汎) / 日周;
    *平交入轉 = fmod(入轉(积, 閏餘, 年) + *平交日 * 日周, 轉終分);
    if (*平交入轉 < 0) *平交入轉 += 轉終分;
}
void 正交日辰(int 年, 勘 k, int *日辰, double *分, double *平交日) {
    int 日, 疾否; double 分0, 閏餘, 平交入轉, c, 行度, 改, 总; double 积;
    天正經朔(年, k, &日, &分0, &閏餘, &积);
    朔後平交(积, 閏餘, 年, 平交日, &平交入轉);
    c = 遲疾差(平交入轉, &疾否, &行度);
    改 = (疾否 ? -c : c) * 限分 / 遲疾限下行度(行度);
    总 = (double)日 * 日周 + 分0 + *平交日 * 日周 + 改;
    *日辰 = (int)(总 / 日周) % 紀法;
    *分 = fmod(总, (double)日周);
}
double 正交黃道月度(int 年, 勘 k, double *距後度) {
    int 日; double 分, 閏餘, 平交日, 平交入轉, 經朔中積, v; double 积;
    天正經朔(年, k, &日, &分, &閏餘, &积);
    朔後平交(积, 閏餘, 年, &平交日, &平交入轉);
    經朔中積 = 入盈縮(閏餘) / 日周;
    *距後度 = 平交日 * 月平行;
    v = fmod(經朔中積 + *距後度, 周天度);
    return v < 0 ? v + 周天度 : v;
}
double 正交二至後限(double 冬至距正交積度, int *冬至後) {
    double d = fmod(冬至距正交積度, 周天度), v;
    if (d < 0) d += 周天度;
    *冬至後 = (d <= 半歲周日);
    v = *冬至後 ? d : (d - 半歲周日);
    return (v <= 象限) ? v : (半歲周日 - v);
}
void 定差距差定限度(double 初末限, int 冬至後, double *定差, double *距差, double *定限度) {
    double v;
    *定差 = 初末限 * 14.66 / 象限;
    *距差 = 14.66 - *定差;
    v = 24.0 * *定差 / 14.66;
    *定限度 = 冬至後 ? (98.0 - v) : (98.0 + v);
}

int 四正赤道宿度(int 年, 勘 k, const char *名[4], const char *宿[4], double 度[4]) {
    return 四正赤道日度(年, k, 名, 宿, 度);
}

double 月離赤道正交宿度(int 年, 勘 k, const char **宿, double *宿度,
                        const char **正, int *在初, double *距差) {
    double 距後度, 黃道正交 = 正交黃道月度(年, k, &距後度), d, v, 限, 定差, 定限度;
    double 基, 积, 冬宿度; const char *s;
    int 冬至後;
    d = fmod(黃道正交, 周天度); if (d < 0) d += 周天度;
    冬至後 = (d <= 半歲周日);
    v = 冬至後 ? d : d - 半歲周日;
    *在初 = (v <= 象限);
    限 = 正交二至後限(黃道正交, &冬至後);
    定差距差定限度(限, 冬至後, &定差, 距差, &定限度);
    基 = 冬至赤道日度(年, k, &s, &冬宿度) + (冬至後 ? 1 : 3) * 象限;
    if (冬至後) 积 = *在初 ? 基 + *距差 : 基 - *距差;
    else        积 = *在初 ? 基 - *距差 : 基 + *距差;
    *正 = 冬至後 ? "春正" : "秋正";
    *宿 = 命宿於(积, 赤道宿度, 宿數, "虚", 6.0, 宿度);
    return 积;
}

int 正交後赤道宿積度(int 年, 勘 k, 交積位 出[28]) {
    static const char *交名[4] = {"正交後", "半交後", "中交後", "半交後"};
    const char *宿, *正; double 宿度, 距差, s; int 在初, i, j, i0 = 0, 段;
    月離赤道正交宿度(年, k, &宿, &宿度, &正, &在初, &距差);
    for (i = 0; i < 宿數; ++i) if (strcmp(赤道宿度[i].名, 宿) == 0) { i0 = i; break; }
    s = 赤道宿度[i0].度 - 宿度;
    for (i = 1; i <= 28; ++i) {
        double 交後, L; int 初;
        j = (i0 + i) % 28;
        段 = (int)(s / 象限);
        交後 = s - 段 * 象限;
        初 = (交後 <= 半象);
        L = 初 ? 交後 : 象限 - 交後;
        出[i-1].宿 = 赤道宿度[j].名; 出[i-1].積 = s;
        出[i-1].交名 = 交名[段 % 4]; 出[i-1].限 = 初 ? L : -L;
        s += 赤道宿度[j].度;
    }
    return 28;
}
double 白道出入赤道(double 定差, int 冬至後, double *白定差) {
    double v = 定差 * 25.0 / 61.0;
    double 内外度 = 冬至後 ? (23.90 - v) : (23.90 + v);
    *白定差 = 内外度 / 周天六之一;
    return 内外度;
}
double 白道去極度(double 交後初末限, double 白定差, int 正交後, double *内外度) {
    double 白道積 = 象限 - 交後初末限, 差率, 積;
    int n = (int)(白道積 < 0 ? 0 : 白道積);
    if (n > 積差數 - 2) n = 積差數 - 2;
    差率 = 積差[n + 1] - 積差[n];
    積 = 積差[n] + (白道積 - (double)n) * 差率;
    *内外度 = (周天六之一 - 積) * 白定差;
    return 正交後 ? (象限 + *内外度) : (象限 - *内外度);
}

int 每交白道積度及宿次(int 年, 勘 k, 白道位 出[28]) {
    交積位 積[28]; double 定積[28], 距後, 黃道正交, 限, 定差, 距差, 定限度, v; 
    int 冬至後, i;
    黃道正交 = 正交黃道月度(年, k, &距後);
    限 = 正交二至後限(黃道正交, &冬至後);
    定差距差定限度(限, 冬至後, &定差, &距差, &定限度);
    正交後赤道宿積度(年, k, 積);
    for (i = 0; i < 28; ++i) {
        double L = fabs(積[i].限), d = (定限度 - L) * L / 1000.0;
        int 加 = (strcmp(積[i].交名, "正交後") == 0 || strcmp(積[i].交名, "中交後") == 0);
        定積[i] = 加 ? 積[i].積 + d : 積[i].積 - d;
    }
    for (i = 0; i < 28; ++i) {
        v = fmod(定積[(i + 1) % 28] - 定積[i], 周天度);
        if (v < 0) v += 周天度;
        出[i].宿 = 積[i].宿; 出[i].定積 = 定積[i]; 出[i].宿度 = v;
    }
    return 28;
}

double 定朔弦望加時白道月度(double 月離赤道正交積度, double 加時赤道月度,
                            double 定限度, double *定差, const char **名, double *限) {
    static const char *交名[4] = {"正交後", "半交後", "中交後", "半交後"};
    double 正交後 = fmod(加時赤道月度 - 月離赤道正交積度, 周天度), 交後, L, 定積, r;
    int 段, 在初, 加;
    if (正交後 < 0) 正交後 += 周天度;
    段 = (int)(正交後 / 象限);
    交後 = 正交後 - 段 * 象限;
    *名 = 交名[段 % 4];
    在初 = (交後 <= 半象);
    L = 在初 ? 交後 : 象限 - 交後;
    *定差 = (定限度 - L) * L / 1000.0;
    加 = (strcmp(*名, "正交後") == 0 || strcmp(*名, "中交後") == 0);
    定積 = 加 ? 正交後 + *定差 : 正交後 - *定差;
    *限 = 在初 ? L : -L;
    r = fmod(月離赤道正交積度 + 定積, 周天度);
    return r < 0 ? r + 周天度 : r;
}

void 定朔弦望夜半晨昏入轉(double 經朔入轉, double 加減差, double 日下分,
                          double 晨分, double 昏分,
                          double *加時, double *夜半, double *晨轉, double *昏轉) {
    double a = fmod(經朔入轉 + 加減差, 轉終分); if (a < 0) a += 轉終分;
    double b = fmod(a - 日下分, 轉終分);        if (b < 0) b += 轉終分;
    *加時 = a; *夜半 = b;
    *晨轉 = fmod(b + 晨分, 轉終分); if (*晨轉 < 0) *晨轉 += 轉終分;
    *昏轉 = fmod(b + 昏分, 轉終分); if (*昏轉 < 0) *昏轉 += 轉終分;
}

double 夜半月度(double 日下分, double 入轉日, double 加時定積度) {
    return 加時定積度 - 日下分 * 轉定度於(入轉日) / 日周;
}

double 晨昏月度(double 晨昏分, double 夜半入轉日, double 夜半定積度) {
    return 夜半定積度 + 晨昏分 * 轉定度於(夜半入轉日) / 日周;
}

int 逐日晨昏白道宿次(double 起晨昏度, int 相距日, double 相距度,
                     double 起入轉日, double *出) {
    double 轉[512], 和 = 0, 日差, 度 = 起晨昏度;
    int k;
    if (相距日 <= 0 || 相距日 > 512) return 0;
    for (k = 0; k < 相距日; ++k) { 轉[k] = 轉定度於(起入轉日 + k); 和 += 轉[k]; }
    日差 = (相距度 - 和) / 相距日;
    for (k = 0; k < 相距日; ++k) {
        出[k] = fmod(度, 周天度); if (出[k] < 0) 出[k] += 周天度;
        度 += 轉[k] + 日差;
    }
    return 相距日;
}

double 去極度(double 黃道積度, double *δ, int *外) {
    double 限 = 入限(黃道積度, 外);

    *δ = (限 < 91) ? _插(內外度, 內外度數, 限)
                   : 內外度[內外度數 - 1] * (91.3125 - 限) / 0.3125;
    if (*δ < 0) *δ = 0;

    return *外 ? (象限 + *δ) : (象限 - *δ);
}
double 半晝夜分(double 黃道積度) {
    static double 夏[冬晝數]; static int 备 = 0;
    int 外; double 限 = 入限(黃道積度, &外); const double *t;
    int i;
    if (!备) { for (i = 0; i < 冬晝數; ++i) 夏[i] = 半日周 - 冬晝[i]; 备 = 1; }
    t = 外 ? 冬晝 : 夏;
    if (限 < 91) return _插(t, 冬晝數, 限);
    return t[冬晝數 - 1] + (t[冬晝數 - 1] - t[冬晝數 - 2]) * (限 - 91);
}
void 日出入晨昏(double 半夜分, double *日出, double *日入, double *晨, double *昏) {
    *日出 = 半夜分; *日入 = 日周 - *日出; *晨 = *日出 - 昏明; *昏 = *日入 + 昏明;
}
void 晝夜刻(double 半夜分, double *晝, double *夜) {
    *夜 = 半夜分 * 2 / 100.0; *晝 = 100.0 - *夜;
}
void 更點率(double 晨分, double *更率, double *點率) {
    *更率 = 晨分 * 2 / 5.0; *點率 = *更率 / 5.0;
}
void 更點辰刻(int 更, int 點, double 昏分, double 更率, double 點率, char *出) {
    double v = fmod(昏分 + (更 - 1) * 更率 + (點 - 1) * 點率, (double)日周);
    if (v < 0) v += 日周;
    刻时(v, 出);
}
void 距中度更差度(double 晨分, double *距中分, double *距中度, double *更差度) {
    *距中分 = 日周 / 2.0 - 晨分;

    *距中度 = *距中分 * 恒星日度 / 日周;

    *更差度 = (半恒星日度 - *距中度) * 2 / 5;
}
int 昏明五更中星(double 晨分, double 午中赤道日度, char 出[6][48]) {
    double 距中分, 距中度, 更差度, v, d; int g; const char *宿;
    距中度更差度(晨分, &距中分, &距中度, &更差度);
    v = 午中赤道日度 + 距中度;
    for (g = 0; g < 6; ++g) {
        宿 = 命宿於(v, 赤道宿度, 宿數, "虚", 6.0, &d);
        sprintf(出[g], "%s%.2f度", 宿, d);
        v += 更差度;
    }
    return 6;
}
void 九服漏刻(double 去赤道内外度, double 至夜刻, double *夜刻, double *晝刻, double *至差刻) {
    double v;
    *至差刻 = fabs(至夜刻 - 50.0);

    v = 去赤道内外度 * *至差刻 * 10 / 239.0;
    *夜刻 = 50.0 + (去赤道内外度 >= 0 ? -v : fabs(v));
    *晝刻 = 100.0 - *夜刻;
}

double 入交(double 积, double 閏餘, int 年) {
    double v;
    if (年 <= 曆元) {
        v = fmod((double)积 + 閏餘 - 交應, 交終分);
        if (v < 0) v += 交終分;
        v = fmod(交終分 - v, 交終分);
    } else {
        v = fmod((double)积 + 交應 - 閏餘, 交終分);
    }
    if (v < 0) v += 交終分;
    return v;
}

void 定朔望夜半入交(double 入交汎日, double 經朔望小餘, int 大月,
                    double *夜半, double *次) {
    double v = fmod(入交汎日 - 經朔望小餘, 交終分); if (v < 0) v += 交終分;
    *夜半 = v;
    v = fmod(v + (大月 ? 2.0 : 1.0) * 日周 + 7877.76, 交終分); if (v < 0) v += 交終分;
    *次 = v;
}
double 交定度(double 入交分, double 盈縮, int 盈否) {
    double 交常 = (入交分 / 日周) * 月平行;

    double v = fmod(交常 + (盈否 ? 盈縮 : -盈縮), 交終度);
    if (v < 0) v += 交終度;
    return v;
}
double 食甚定分(double 定分, int 月食, double *距午, const char **位) {
    double x, 時差, 甚, q;
    if (!月食) {
        int 中前 = 定分 < 日周 / 2.0;
        x = 中前 ? (日周 / 2.0 - 定分) : (定分 - 日周 / 2.0);

        時差 = (x * (日周 / 2.0 - x)) / 100.0 / 96.0;
        *距午 = x + 時差; *位 = 中前 ? "中前" : "中後";
        甚 = fmod(中前 ? 定分 - 時差 : 定分 + 時差, (double)日周);
        return 甚 < 0 ? 甚 + 日周 : 甚;
    }
    q = 日周 / 4.0;
    if      (定分 <= q)          { x = 定分;              *位 = "卯前"; }
    else if (定分 <= 日周 / 2.0) { x = 日周 / 2.0 - 定分;  *位 = "卯後"; }
    else if (定分 <= 3 * q)      { x = 定分 - 日周 / 2.0;  *位 = "酉前"; }
    else                         { x = 日周 - 定分;        *位 = "酉後"; }
    時差 = (x * x) / 100.0 / 478.0;
    *距午 = x + 時差;
    甚 = fmod((定分 < 日周 / 2.0) ? 定分 + 時差 : 定分 - 時差, (double)日周);
    return 甚 < 0 ? 甚 + 日周 : 甚;
}
double 南北差(double 定度, double 距午定分, double 半晝, int *号) {
    double L = (定度 <= 象限) ? 定度 : (半歲周日 - 定度);
    double 汎 = 4.46 - (L * L) / 1870.0;

    double 減 = (半晝 != 0) ? 汎 * 距午定分 / 半晝 : 0.0;
    if (減 <= 汎) { *号 = 1; return 汎 - 減; }
    *号 = -1; return 減 - 汎;
}
double 東西差(double 定度, double 距午定分, int *号) {
    double 汎 = (定度 * (半歲周日 - 定度)) / 1870.0;
    double 定 = 汎 * 距午定分 / (日周 / 4.0);
    if (定 > 汎) { *号 = 1; return 2 * 汎 - 定; }
    *号 = 1; return 定;
}
double 日食去交(double 交定, double 正交限, double 中交限, int *陰, int *前) {
    double a = (交定 <= 中交限) ? (中交限 - 交定) : (交定 - 中交限);
    int a陰 = !(交定 <= 中交限), a前 = (交定 <= 中交限);
    double 正定 = (交定 <= 7.0) ? 交定 + 交終度 : 交定;
    double b = (正定 <= 正交限) ? (正交限 - 正定) : (正定 - 正交限);
    int b陰 = (正定 <= 正交限), b前 = (正定 <= 正交限);
    if (a <= b) { *陰 = a陰; *前 = a前; return a; }
    *陰 = b陰; *前 = b前; return b;
}
double 月食去交(double 交定, int *陰, const char **前後) {
    double v;
    *陰 = !(交定 <= 交中度);
    v = *陰 ? (交定 - 交中度) : 交定;
    if (v <= 後準) { *前後 = "後"; return v; }
    if (v >= 前準) { *前後 = "前"; return 交中度 - v; }
    *前後 = "—"; return v;
}
double 食分(double 去交, int 陰, int 月食) {
    double 限 = 月食 ? 月食限 : (陰 ? 日食陰歷限 : 日食陽歷限);
    double 法 = 月食 ? 月食定法 : (陰 ? 日食陰歷定法 : 日食陽歷定法);
    if (去交 >= 限) return 0.0;
    return (限 - 去交) * 100.0 / 法;
}
double 定用分(double 食分值, double 行度, int 月食) {
    double 上 = 月食 ? 30.0 : 20.0, 因 = 月食 ? 4920.0 : 5740.0;

    double v = 食分值 * (上 - 食分值);
    if (v <= 0) return 0.0;
    return sqrt(v) * 因 / 入定限行度(行度);
}
五限位 月食五限(double 食分值, double 行度, double 甚分) {
    五限位 r; double 用 = 定用分(食分值, 行度, 1), 既内值, v, 内分, 外分;
    memset(&r, 0, sizeof r);
    r.定用 = 用; r.食甚 = 甚分;
    if (食分值 <= 10.0) {
        r.初虧 = 甚分 - 用; r.復圓 = 甚分 + 用; r.既 = 0; return r;
    }
    既内值 = 食分值 - 10.0; v = 既内值 * (10.0 - 既内值);
    内分 = (v > 0) ? sqrt(v) * 4920.0 / 入定限行度(行度) : 0.0;
    外分 = 用 - 内分;
    r.初虧 = 甚分 - 用; r.食既 = r.初虧 + 外分;
    r.生光 = 甚分 + 内分; r.復圓 = 甚分 + 内分 + 外分;
    r.既内 = 内分; r.既外 = 外分; r.既 = 1;
    return r;
}

int 月食入更點(double 晨分, const double *諸分, int n, 更點位 *出) {
    double 更法 = 晨分 * 2 / 5.0, 點法 = 更法 / 5.0, 昏分 = 日周 - 晨分, x;
    int i;
    for (i = 0; i < n; ++i) {
        出[i].分 = 諸分[i];
        if (諸分[i] >= 昏分)      x = 諸分[i] - 昏分;
        else if (諸分[i] <= 晨分) x = 諸分[i] + 晨分;
        else { 出[i].更 = -1; 出[i].點 = -1; continue; }
        出[i].更 = (int)(x / 更法);
        出[i].點 = (int)((x - 出[i].更 * 更法) / 點法 + 0.5);
    }
    return n;
}
const char *食所起(double 食分值, int 陰, int 月食) {
    if (!月食) {
        if (食分值 >= 8) return "初起正西，復於正東";
        return 陰 ? "初起西北，甚於正北，復於東北" : "初起西南，甚於正南，復於東南";
    }
    if (食分值 >= 8) return "初起正東，復於正西";
    return 陰 ? "初起東南，甚於正南，復於西南" : "初起東北，甚於正北，復於西北";
}
double 帶食所見(double 食甚分, double 日出入分, double 初虧, double 復圓,
                double 所食分, double 用分) {
    double 差, v;
    if (!(初虧 <= 日出入分 && 日出入分 <= 復圓) || 用分 <= 0) return -1;
    差 = fabs(食甚分 - 日出入分);
    v = 所食分 - 差 * 所食分 / 用分;
    return v > 0 ? v : 0;
}

double 食甚宿次(double 食甚入盈縮歷定度, int 盈否, int 年, int 望, 勘 k,
                const char **宿, double *度) {
    double 定積 = 食甚入盈縮歷定度 + (盈否 ? 0.0 : 半歲周日), 黃, v;
    const char *冬宿;
    if (望) 定積 += 半周天;
    黃 = 冬至加時黃道日度(年, k, &冬宿);
    v = fmod(黃道積度於(冬宿, 黃) + 定積, 周天度); if (v < 0) v += 周天度;
    *宿 = 命宿於(v, 黃道宿度, 宿數, NULL, 0.0, 度);
    return 定積;
}

int 諸段(const char *星, int 年, 勘 k, 段積位 *出, double *末積日, double *末積度) {
    平合位 q = 平合定積(星, 年, k);
    const 星率位 *p = 率(星);
    double 积日 = q.定積, 积度 = 0; int i;
    for (i = 0; i < p->数; ++i) {
        出[i].段 = p->段[i].名; 出[i].積日 = 积日; 出[i].積度 = 积度;
        出[i].初行率 = p->段[i].初行率; 出[i].限度 = p->段[i].限度;
        积日 += p->段[i].段日;
        积度 += p->段[i].平度;
    }
    if (末積日) *末積日 = 积日;
    if (末積度) *末積度 = 积度;
    return p->数;
}
double 平合(const char *星, int 年, 勘 k, double *後合分) {
    const 星率位 *p = 率(星);
    double 积 = (double)中積(年, k), 前合;
    if (年 <= 曆元) {
        *後合分 = fmod(积 - p->合應, p->周率);
        if (*後合分 < 0) *後合分 += p->周率;
    } else {
        前合 = fmod(积 + p->合應, p->周率);
        if (前合 < 0) 前合 += p->周率;
        *後合分 = p->周率 - 前合;
    }
    return *後合分 / 日周;
}
double 入歷(const char *星, int 年, 勘 k, double 後合分) {
    const 星率位 *p = 率(星);
    double 积 = (double)中積(年, k), v;
    if (年 <= 曆元) {
        v = fmod(积 - p->歷應, p->歷率); if (v < 0) v += p->歷率;
        v = fmod(p->歷率 - v, p->歷率) + 後合分;
    } else v = fmod(积 + p->歷應 + 後合分, p->歷率);
    v = fmod(v, p->歷率); if (v < 0) v += p->歷率;
    return v / p->度率;
}

double 五星盈縮差(const char *星, double 入歷度, int *盈否) {
    const 星率位 *p = 率(星);
    double v = fmod(入歷度, 歷度), h, 限, L, 立, 平, 定;
    int 盈组;
    if (v < 0) v += 歷度;
    *盈否 = (v < 歷中);
    h = *盈否 ? v : (v - 歷中);
    限 = (strcmp(星, "火") == 0) ? (*盈否 ? 火盈初限 : 火縮初限) : 象限;

    L = (h <= 限) ? h : (歷中 - h);
    盈组 = (strcmp(星, "火") == 0) ? (*盈否 == (h <= 限)) : *盈否;
    立 = 盈组 ? p->盈立差 : p->縮立差;
    平 = 盈组 ? p->盈平差 : p->縮平差;
    定 = 盈组 ? p->盈定差 : p->縮定差;
    return (定 + (立 * L + 平) * L) * L / 1e8;
}

double 五星盈縮差_又術(const char *星, double 入歷度, int *盈否) {
    const 星率位 *p = 率(星);
    double v = fmod(入歷度, 歷度), h, 限, L;
    三次差 三; 立成位 t[256]; int n, 盈组;
    if (v < 0) v += 歷度;
    *盈否 = (v < 歷中);
    h = *盈否 ? v : v - 歷中;
    限 = (strcmp(星, "火") == 0) ? (*盈否 ? 火盈初限 : 火縮初限) : 象限;
    L = (h <= 限) ? h : (歷中 - h);
    盈组 = (strcmp(星, "火") == 0) ? (*盈否 == (h <= 限)) : *盈否;
    三.立差 = 盈组 ? p->盈立差 : p->縮立差;
    三.平差 = 盈组 ? p->盈平差 : p->縮平差;
    三.定差 = 盈组 ? p->盈定差 : p->縮定差;
    n = (int)(L / 歷策);
    if (n > 253) n = 253;
    立成(三, n + 2, 歷策, 1.0, t);
    return (t[n].積 + t[n].加分 * (L - n * 歷策) / 歷策) / 1e8;
}
平合位 平合定積(const char *星, int 年, 勘 k) {
    平合位 r; double 後合分, 差, 总, 分0; int 盈否, 日0;
    r.中積 = 平合(星, 年, k, &後合分);
    r.入歷 = 入歷(星, 年, k, 後合分);
    差 = 五星盈縮差(星, r.入歷, &盈否);
    r.盈縮 = 差; r.盈否 = 盈否;
    r.定積 = r.中積 + (盈否 ? 差 : -差);
    天正冬至(年, k, &日0, &分0);
    总 = (double)日0 * 日周 + 分0 + r.定積 * 日周;
    r.分 = fmod(总, (double)日周);
    干支((long)(总 / 日周), r.日辰);
    return r;

}

int 平合諸段所在月日(const char *星, int 年, 勘 k, 月日位 *出) {
    const 星率位 *p = 率(星);
    平合位 q = 平合定積(星, 年, k);
    double 閏餘, 分0, 閏日, 朔策 = 朔實 / 日周, 积日 = q.定積, v;
    double 积; int 日0, i;
    天正經朔(年, k, &日0, &分0, &閏餘, &积);
    閏日 = 閏餘 / 日周;
    for (i = 0; i < p->数; ++i) {
        v = 积日 + 閏日;
        出[i].段 = p->段[i].名;
        出[i].月數 = (int)floor(v / 朔策);
        出[i].入月 = v - 出[i].月數 * 朔策;
        积日 += p->段[i].段日;
    }
    return p->数;
}

int 平合諸段加時定星(const char *星, int 年, 勘 k, 定星位 *出) {
    const 星率位 *p = 率(星);
    double 後合分, 入歷0, 黃, 基, 中星 = 0, 累限 = 0, 倍, 差, v, d;
    const char *冬宿; int i, 盈否;
    平合(星, 年, k, &後合分);
    入歷0 = 入歷(星, 年, k, 後合分);
    黃 = 冬至加時黃道日度(年, k, &冬宿);
    基 = 黃道積度於(冬宿, 黃);
    倍 = (strcmp(星, "金") == 0) ? 2.0 : ((strcmp(星, "水") == 0) ? 3.0 : 1.0);
    for (i = 0; i < p->数; ++i) {
        double x = fmod(入歷0 + 累限, 歷度); if (x < 0) x += 歷度;
        差 = 五星盈縮差(星, x, &盈否);
        出[i].定星 = 中星 + (盈否 ? 差 : -差) * 倍;
        v = fmod(基 + 出[i].定星, 周天度); if (v < 0) v += 周天度;
        出[i].段 = p->段[i].名;
        出[i].宿 = 命宿於(v, 黃道宿度, 宿數, NULL, 0.0, &d);
        出[i].度 = d;
        中星 += p->段[i].平度; 累限 += p->段[i].限度;
    }
    return p->数;
}

double 諸段初日夜半定星(double 初行率, double 加時分, double 加時定星, int 退) {
    double v = 初行率 * 加時分 / 日周;
    return 退 ? 加時定星 + v : 加時定星 - v;
}
int 諸段平行分(const char *星, double *出) {
    const 星率位 *p = 率(星); int i;
    for (i = 0; i < p->数; ++i) 出[i] = p->段[i].段日 ? p->段[i].平度 / p->段[i].段日 : 0.0;
    return p->数;
}
int 諸段增減差(const char *星, 段差位 *出) {
    const 星率位 *p = 率(星);
    double 平[32], 增[32], 初[32], 末[32], 差[32];
    int 有[32], i, n = p->数, 外三;
    for (i = 0; i < 32; ++i) { 增[i]=初[i]=末[i]=差[i]=0; 有[i]=0; }
    諸段平行分(星, 平);
    外三 = (!strcmp(星,"木") || !strcmp(星,"火") || !strcmp(星,"土"));
    for (i = 0; i < n; ++i) {
        const char *名 = p->段[i].名; double 前, 後, g; int 前多後少;
        if (strstr(名,"伏") || strstr(名,"退") || 前遲(星,名) || 後遲(星,名)) continue;
        前 = (i > 0) ? 平[i-1] : 平[i]; 後 = (i+1 < n) ? 平[i+1] : 平[i];
        g = fabs(前 - 後) * 2 / 10;

        前多後少 = (i > 0 && i+1 < n && 平[i-1] > 平[i+1]);
        增[i] = g; 有[i] = 1;
        初[i] = 前多後少 ? 平[i] + g : 平[i] - g;
        末[i] = 前多後少 ? 平[i] - g : 平[i] + g;

        差[i] = (p->段[i].段日 > 1) ? (g * 2) / (p->段[i].段日 - 1) : 0.0;
    }
    for (i = 0; i < n; ++i) {
        const char *名 = p->段[i].名; double v = 平[i], g, a, 初絕, 号;
        int 晨;
        if (!strstr(名, "退")) continue;
        if (外三) g = fabs(v * 6 / 10);
        else if (!strcmp(星,"金")) g = fabs(v * 3 / 10 / 2);
        else g = fabs(v / 2);
        晨 = (strncmp(名, "晨", 3) == 0);
        a = fabs(v);
        初絕 = 外三 ? (晨 ? a - g : a + g) : (晨 ? a + g : a - g);
        号 = (v < 0) ? -1.0 : 1.0;
        增[i] = g; 有[i] = 1;
        初[i] = 号 * 初絕; 末[i] = 号 * (2 * a - 初絕);
        差[i] = (p->段[i].段日 > 1) ? (g * 2) / (p->段[i].段日 - 1) : 0.0;
    }
    for (i = 0; i < n; ++i) {
        const char *名 = p->段[i].名; double v = 平[i], 有值, g; int 邻 = 0;
        if (strstr(名, "退")) continue;
        if (!strcmp(名,"合伏") && i+1 < n && 有[i+1]) { 末[i] = 初[i+1] + 差[i+1]/2; 邻 = 1; }
        else if (strstr(名,"伏") && i > 0 && 有[i-1]) { 初[i] = 末[i-1] + 差[i-1]/2; 邻 = 2; }
        else if (前遲(星,名) && i > 0 && 有[i-1]) { 初[i] = 末[i-1] - 2*差[i-1]; 邻 = 2; }
        else if (後遲(星,名) && i+1 < n && 有[i+1]) { 末[i] = 初[i+1] - 2*差[i+1]; 邻 = 1; }
        if (!邻) continue;
        有值 = (!strcmp(名,"合伏") || 邻 == 1) ? 末[i] : 初[i];
        g = fabs(有值 - v);
        增[i] = g; 有[i] = 1;
        if (!strcmp(名,"合伏")) 初[i] = (末[i] < v) ? v + g : v - g;
        else if (邻 == 2)       末[i] = (初[i] < v) ? v + g : v - g;
        else                    初[i] = (末[i] < v) ? v + g : v - g;
        差[i] = (p->段[i].段日 > 1) ? (g * 2) / (p->段[i].段日 - 1) : 0.0;
    }
    for (i = 0; i < n; ++i) {
        出[i].名 = p->段[i].名; 出[i].平行分 = 平[i]; 出[i].增減差 = 增[i];
        出[i].初日行 = 有[i] ? 初[i] : 平[i];
        出[i].末日行 = 有[i] ? 末[i] : 平[i];
        出[i].日差 = 差[i];
    }
    return n;
}
int 每日星行(const char *星, int 段序, double *出, int 上限) {
    段差位 g[32]; const 星率位 *p = 率(星); int n = 諸段增減差(星, g), N, k; double 向;
    if (段序 < 0 || 段序 >= n) return 0;
    N = (int)p->段[段序].段日;
    if (N > 上限) N = 上限;
    向 = (g[段序].初日行 > g[段序].末日行) ? -1.0 : 1.0;
    for (k = 0; k < (N > 0 ? N : 0); ++k) 出[k] = g[段序].初日行 + 向 * g[段序].日差 * k;
    return N > 0 ? N : 0;
}

int 每日星行宿次(const char *星, int 段序, double 初日夜半定星,
                 const char **宿出, double *度出, int 上限) {
    double 每日[512], 度 = 初日夜半定星, v; int n, i;
    if (上限 > 512) 上限 = 512;
    n = 每日星行(星, 段序, 每日, 上限);
    for (i = 0; i < n; ++i) {
        v = fmod(度, 周天度); if (v < 0) v += 周天度;
        宿出[i] = 命宿於(v, 黃道宿度, 宿數, NULL, 0.0, &度出[i]);
        度 += 每日[i];
    }
    return n;
}
double 見伏入盈縮歷(double 定積日, int *盈) {
    double 歲周 = (double)歲實 / 日周, d = fmod(定積日, 歲周), v;
    if (d < 0) d += 歲周;
    *盈 = (d <= 半歲周日);
    v = *盈 ? d : (d - 半歲周日);
    return (v <= 象限) ? v : (半歲周日 - v);
}
double 見伏行差(const char *星, double 段初日星行分, double 段初日太陽行分,
                int 退合, int 水夕伏晨見) {
    if (水夕伏晨見) return 段初日太陽行分;
    if (退合 && (!strcmp(星,"金") || !strcmp(星,"水")))
        return 段初日星行分 + 段初日太陽行分;
    return fabs(段初日星行分 - 段初日太陽行分);
}
double 定合見伏汎積(const char *星, double 定積日, double 盈縮差值, int 盈否,
                    double 行差, int 退合) {
    double 差, 日;
    if (!strcmp(星,"木") || !strcmp(星,"火") || !strcmp(星,"土")) return 定積日;
    差 = 盈縮差值 * (!strcmp(星,"水") ? 2 : 1);
    日 = 行差 ? 差 / 行差 : 0.0;
    if (退合) return 定積日 + (盈否 ? 日 : -日);
    return 定積日 - (盈否 ? 日 : -日);
}
定合位 定合定積定星(const char *星, int 年, 勘 k, int 退合) {
    定合位 r; 平合位 q = 平合定積(星, 年, k); 段差位 g[32];
    double 星行分, 日行, 总, 分0; int 太陽盈, 日0, 外三;
    諸段增減差(星, g);
    星行分 = g[0].初日行;
    r.太陽積 = 太陽盈縮積(q.定積, &太陽盈); r.太陽盈 = 太陽盈;
    日行 = 太陽行度(q.定積 * 日周);
    r.行差 = 見伏行差(星, 星行分, 日行, 退合, 0);
    r.汎積 = 定合見伏汎積(星, q.定積, q.盈縮, q.盈否, r.行差, 退合);
    r.距合差日 = r.行差 ? r.太陽積 / r.行差 : 0.0;
    r.距合差度 = r.太陽積 - r.距合差日 * 日行;
    外三 = (!strcmp(星,"木") || !strcmp(星,"火") || !strcmp(星,"土"));
    if (外三) r.定積 = 太陽盈 ? r.汎積 - r.距合差日 : r.汎積 + r.距合差日;
    else               r.定積 = 太陽盈 ? r.汎積 + r.距合差日 : r.汎積 - r.距合差日;
    r.定星 = 太陽盈 ? r.距合差度 : -r.距合差度;
    天正冬至(年, k, &日0, &分0);
    总 = (double)日0 * 日周 + 分0 + r.定積 * 日周;
    r.分 = fmod(总, (double)日周);
    干支((long)(总 / 日周), r.日辰);
    return r;
}

int 徑求合伏定日(const char *星, double 夜半黃道日度, double 星夜半黃道宿次,
                 double 太陽行分, double 星行分, int 退合,
                 double 次日日度, double 次日星宿次) {
    double 餘, 今, 次;
    if (strcmp(星,"木")==0 || strcmp(星,"火")==0 || strcmp(星,"土")==0) {
        餘 = fmod(星夜半黃道宿次 - 夜半黃道日度, 周天度); if (餘 < 0) 餘 += 周天度;
        return 餘 <= 太陽行分;
    }
    if (!退合) {
        餘 = fmod(夜半黃道日度 - 星夜半黃道宿次, 周天度); if (餘 < 0) 餘 += 周天度;
        return 餘 <= fabs(星行分);
    }
    今 = fmod(星夜半黃道宿次 - 夜半黃道日度, 周天度); if (今 < 0) 今 += 周天度;
    次 = fmod(次日星宿次 - 次日日度, 周天度);          if (次 < 0) 次 += 周天度;
    return (今 > 0 && 今 < 象限 && 次 > 周天度 - 象限);
}
double 木火土定見伏(const char *星, double 汎積, int 見, int 晨, double 行差) {
    double 歲周 = (double)歲實 / 日周, v, w, 度, 日;
    v = fmod(晨 ? 汎積 + 91.31106 : 汎積 - 91.31106, 歲周);
    if (v < 0) v += 歲周;
    w = (v <= 半歲周日) ? v * v : (歲周 - v) * (歲周 - v);
    度 = w / 75.0 / 100.0;
    日 = 行差 ? 度 * 率(星)->伏見 / 15.0 / 行差 : 0.0;
    return 見 ? 汎積 + 日 : 汎積 - 日;
}
double 金水定見伏(const char *星, double 汎積, int 見, int 晨, double 行差,
                  double 太陽積, int 太陽盈) {
    double 日 = 行差 ? 太陽積 / 行差 : 0.0, 常積, 歲周, v, w, 法, 度, d;
    int 夕見晨伏 = (!晨 && 見) || (晨 && !見), 冬至後, 晨見夕伏;
    常積 = 夕見晨伏 ? (太陽盈 ? 汎積 + 日 : 汎積 - 日)
                    : (太陽盈 ? 汎積 - 日 : 汎積 + 日);
    歲周 = (double)歲實 / 日周;
    常積 = fmod(常積, 歲周); if (常積 < 0) 常積 += 歲周;
    冬至後 = (常積 <= 半歲周日);
    v = 冬至後 ? 常積 : 常積 - 半歲周日;
    w = (v <= 91.31106) ? v * v : (半歲周日 - v) * (半歲周日 - v);
    晨見夕伏 = (晨 && 見) || (!晨 && !見);
    法 = ((冬至後 && 晨見夕伏) || (!冬至後 && !晨見夕伏)) ? 18.0 : 75.0;
    度 = w / 法 / 100.0;
    d = 行差 ? 度 * 率(星)->伏見 / 15.0 / 行差 : 0.0;
    if (晨見夕伏) return 冬至後 ? 常積 + d : 常積 - d;
    return 冬至後 ? 常積 - d : 常積 + d;
}

