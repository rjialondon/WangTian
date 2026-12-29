
#pragma once
#include <cstdint>
#include <cmath>
#include <string>
#include <vector>
#include <optional>
#include <tuple>
#include <utility>
#include <algorithm>
#include "元史數表.hpp"

namespace 授時歷 {

using 分数 = double;

constexpr int      日周 = 10000;
constexpr 分数     歲實 = 3652428.4984;  // 原文 3652425（long long）→ 今修 3652428.4984（分数）；NASA 冬至定
constexpr 分数     朔實 = 295305.89;  // 原文 295305.93 → 今修 295305.89；NASA 朔定
constexpr 分数     氣策 = 歲實 / 24;  // 原文 152184.375 → 今修 由歲實算
constexpr 分数     弦策 = 朔實 / 4;  // 原文 73826.4825 → 今修 由朔實算
constexpr 分数     氣應 = 550732.5;  // 原文 550600（long long）→ 今修 550732.5（分数）；NASA 冬至定
constexpr 分数     閏應 = 202073.7;  // 原文 201850（long long）→ 今修 202073.7（分数）；随氣應同移
constexpr long long 旬周 = 600000;
constexpr int      紀法 = 60;
constexpr int      曆元 = 1281;

constexpr 分数 土王策 = 歲實 / 120;  // 原文 30436.875 → 今修 由歲實算
constexpr int  辰法 = 10000, 半辰法 = 5000, 刻法 = 1200;

constexpr 分数 歲差 = 161.05;  // 原文 150 → 今修 161.05，箕距星定；周天与歲實反向消長，式同原文
constexpr 分数 周天分 = 歲實 + 歲差;  // 原文 3652575（long long）→ 今修 由歲實·歲差算（分数）
constexpr 分数 周天度 = 365.2575;
constexpr 分数 半歲周 = 歲實 / 2;  // 原文 1826212.5 → 今修 由歲實算
constexpr 分数 半歲周日 = 歲實 / (2 * 日周);  // 原文 182.62125 → 今修 由歲實算
constexpr 分数 象限 = 91.314375;
constexpr 分数 盈初縮末限 = 889092.25, 縮初盈末限 = 半歲周 - 盈初縮末限;  // 縮初盈末限 原文 937120.25 → 今修 由半歲周算
struct 三次差 { 分数 立差, 平差, 定差; };
constexpr 三次差 盈 { 29.45, 23370.0, 4876540.0 };  // 原文 31, 24600, 5133200 → 今修 ×0.95；NASA 朔定
constexpr 三次差 縮 { 25.65, 20995.0, 4627070.0 };  // 原文 27, 22100, 4870600 → 今修 ×0.95

constexpr 分数 轉終分 = 275545.57, 轉中 = 轉終分 / 2;  // 原文 275546, 137773 → 今修 275545.57（NASA 朔定），轉中由轉終分算
constexpr int  初限 = 84, 中限 = 168, 周限 = 336;
constexpr 分数 轉應 = 130319.5;  // 原文 131904（long long）→ 今修 130319.5（分数）；随氣應同移
constexpr 分数 轉差 = 19759.93;
constexpr 分数 月平行 = 13.368750;
constexpr 三次差 遲疾 { 320.45, 27706.6, 10954460.0 };  // 原文 325, 28100, 11110000 → 今修 ×0.986；NASA 朔定
constexpr 分数 限數 = 12.20;
constexpr 分数 限分 = 10000.0 / 限數;

struct 勘 { long long 周天分; int 消長每; int 消長每下; };
constexpr 勘 原文   { 3652575, 100,  100  };
constexpr 勘 新勘   { 3652566, 1000, 1000 };
constexpr 勘 無消長 { 3652575, 0,    0    };
constexpr 勘 分向   { 3652575, 100,  1000 };

constexpr 分数 太陽每限行 = 1.0 / 限數;

struct 朔 { 分数 經, 定, 盈縮, 遲疾, 行度, 改正; bool 盈否, 疾否; };
struct 宿 { const char* 名; 分数 度; };

constexpr 分数 北極出地 = 40.95;
constexpr 分数 冬至去極 = 115.2173, 夏至去極 = 67.4113;
constexpr 分数 冬至晝 = 3815.92, 夏至晝 = 6184.08;
constexpr 分数 昏明 = 250;
constexpr 分数 恒星日度 = 366.2575;
constexpr 分数 半恒星日度 = 183.128750, 半周天 = 182.628750;
constexpr 分数 半日周 = 5000.0;

constexpr 分数 交終分 = 272122.24, 交中分 = 136061.12;
constexpr 分数 交差 = 朔實 - 交終分, 交望 = 朔實 / 2;  // 原文 23183.69, 147652.965 → 今修 由朔實算
constexpr 分数 交應 = 260411.56;  // 原文 260187.86 → 今修 随閏應同移
constexpr 分数 交終度 = 363.7934, 交中度 = 181.8967;
constexpr 分数 正交 = 357.64, 中交 = 188.05;
constexpr 分数 日食陽歷限 = 6.0,  日食陽歷定法 = 60;
constexpr 分数 日食陰歷限 = 8.0,  日食陰歷定法 = 80;
constexpr 分数 月食限 = 13.05,    月食定法 = 87;
constexpr 分数 後準 = 15.5, 前準 = 166.3968;
constexpr 分数 交終日 = 交終分 / 日周;
struct 五限 { 分数 初虧, 食既, 食甚, 生光, 復圓, 定用, 既内, 既外; bool 既; };

struct 交 { int 月; bool 望; int 日; 分数 定分, 甚分, 交定, 去交, 食分, 行度, 定度;
            bool 陰, 前; 分数 初虧, 復圓, 定用; bool 既; const char* 所起; };
struct 平合定 { 分数 中積, 入歷, 盈縮; bool 盈否; 分数 定積, 分; std::string 日辰; };
struct 段位 { std::string 名; 分数 積日, 積度, 初行率, 限度; };

struct 段差 { std::string 名; 分数 平行分, 增減差, 初日行, 末日行, 日差; };

struct 定合 { 分数 汎積, 行差, 太陽積; bool 太陽盈;
              分数 距合差日, 距合差度, 定積, 定星, 分; std::string 日辰; };

constexpr 分数 月閏_載 = 9063.82;

struct 用事 { const char* 名; const char* 行; int 日; 分数 分; };
struct 候位 { const char* 氣; int 序; const char* 候; int 日; 分数 分; };
struct 方小計 { const char* 方; 分数 載; };

struct 次位 { const char* 宿; 分数 度; const char* 次; const char* 辰; };

constexpr 分数 沒限 = 16 * 日周 - 氣策;  // 原文 7815.625 → 今修 由氣策算
constexpr 分数 氣盈 = 氣策 - 15 * 日周;  // 原文 2184.375 → 今修 由氣策算
constexpr 分数 朔虚 = 30 * 日周 - 朔實;  // 原文 4694.07 → 今修 由朔實算
constexpr 分数 周應 = 3153147.4;  // 原文 3151075（long long）→ 今修 3153147.4（分数）；SIMBAD 箕距星定
constexpr 分数 半象 = 象限 / 2;

struct 閏位 { int 月; bool 無中氣; 分数 定朔; int 含中氣; };

inline void 天正冬至(int 年, int& 日, 分数& 分, 勘 k = 原文);
inline void 天正經朔(int 年, int& 日, 分数& 分, 分数& 閏餘, 分数& 积, 勘 k = 原文);
inline 分数 入盈縮(分数 閏餘);
inline 分数 盈縮差(分数 入歷分, bool& 盈否);
inline 分数 冬至赤道日度(int 年, std::string& 宿出, 分数& 宿度, 勘 k = 原文);
inline std::vector<std::pair<std::string, 分数>> 推黃道宿度(int 年, 勘 k = 原文);
inline 分数 入轉(分数 积, 分数 閏餘, int 年);
inline 分数 遲疾差(分数 入轉分, bool& 疾否, 分数& 行度);
inline std::vector<朔> 定朔(int 年, int n = 13, 勘 k = 原文);
inline 分数 半晝夜分(分数 黃道積度);
inline void 日出入晨昏(分数 半夜分, 分数& 日出, 分数& 日入, 分数& 晨, 分数& 昏);
inline 分数 入交(分数 积, 分数 閏餘, int 年);
inline 分数 交定度(分数 入交分, 分数 盈縮, bool 盈否);
inline 分数 食甚定分(分数 定分, bool 月食, 分数& 距午, std::string& 位);
inline 分数 南北差(分数 定度, 分数 距午定分, 分数 半晝, int& 号);
inline 分数 東西差(分数 定度, 分数 距午定分, int& 号);
inline 分数 日食去交(分数 交定, 分数 正交限, 分数 中交限, bool& 陰, bool& 前);
inline 分数 月食去交(分数 交定, bool& 陰, std::string& 前後);
inline 分数 食分(分数 去交, bool 陰, bool 月食);
inline 分数 定用分(分数 食分值, 分数 行度, bool 月食);
inline 五限 月食五限(分数 食分值, 分数 行度, 分数 甚分);
inline const char* 食所起(分数 食分值, bool 陰, bool 月食);
inline 平合定 平合定積(const std::string& 星, int 年, 勘 k = 原文);

// 〔本观：原表省零，入轉日二、十八、二十四讀作 14.4029、12.8062、14.3046，皆合表中轉積度之差；十二日原作「十二(四六六)」，係「一四九六」之訛，據積差正為 12.1496〕
inline const std::vector<分数>& 轉定度() {
    static const std::vector<分数> t = {
        14.6764, 14.5573, 14.4029, 14.2130, 13.9877, 13.7271, 13.4446,
        13.2353, 12.9475, 12.6948, 12.4777, 12.2960, 12.1496, 12.0462,
        12.0858, 12.2122, 12.3752, 12.5730, 12.8062, 13.0753, 13.3377,
        13.5712, 13.8511, 14.0955, 14.3046, 14.4782, 14.6163, 14.7154 };
    return t;
}

inline int 消長每於(int 年, 勘 k) { return 年 > 曆元 ? k.消長每下 : k.消長每; }

inline long long 距算(int 年) {
    return 年 > 曆元 ? static_cast<long long>(年 - 曆元)
                    : static_cast<long long>(曆元 - 年);
}

constexpr long long 消長限年 = 20;  // 原文 每百年一限 → 今修 每二十年一限；NASA 冬至定
constexpr 分数 每限消長 = 0.0162;  // 原文 每限一分 → 今修 每限 0.0162 分（合百年 0.081 分）

inline 分数 py模(分数 a, 分数 b) {  // 今修 新增：浮点之模，同 py 之 %
    分数 r = std::fmod(a, b);
    if (r != 0 && ((r < 0) != (b < 0))) r += b;
    return r;
}

inline 分数 中積(int 年, 勘 k = 原文) {
    long long n = 距算(年);
    分数 v = 每限消長 * static_cast<分数>(n / 消長限年);
    return static_cast<分数>(n) * (年 < 曆元 ? 歲實 + v : 歲實 - v);  // 原文 long long，v＝⌊n/每⌋ → 今修 分数，v＝0.0162·⌊n/20⌋；勘不再分档
}

inline std::string 干支(long long n) {
    static const char* 干[10] = {"甲","乙","丙","丁","戊","己","庚","辛","壬","癸"};
    static const char* 支[12] = {"子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥"};
    n = ((n % 60) + 60) % 60;
    return std::string(干[n % 10]) + 支[n % 12];
}
inline 分数 定限行度(分数 轉定度值, bool 以分 = false) {
    分数 v = (轉定度值 - 1.0) / 限數;
    return 以分 ? v * 100.0 : v;
}
inline 分数 朔弦望限行度(分数 入轉分) {
    分数 轉 = std::fmod(入轉分, 轉終分);
    if (轉 < 0) 轉 += 轉終分;
    const 分数 歷 = std::fmod(轉, 轉中), 平行 = 1.0962;
    if (歷 >= 81 * 820 && 歷 < 86 * 820) return 平行;
    const bool 初 = 歷 < 81 * 820;
    const 分数 限 = (初 ? 歷 : 轉中 - 歷) / 820.0;
    const 分数 損益 = (遲疾.定差 - 遲疾.平差 * (2 * 限 + 1)
        - 遲疾.立差 * (3 * 限 * (限 + 1) + 1)) / 1e8;
    return ((轉 < 轉中) == 初) ? 平行 + 損益 : 平行 - 損益;
}
inline 分数 遲疾限下行度(分数 轉定度值) { return 定限行度(轉定度值, false); }
inline 分数 入定限行度(分数 轉定度值)   { return 定限行度(轉定度值, true); }

inline 分数 _插(const std::vector<分数>& 表, 分数 x) {
    if (x <= 0) return 表[0];
    size_t n = static_cast<size_t>(x);
    if (n >= 表.size() - 1) return 表.back();
    return 表[n] + (x - static_cast<分数>(n)) * (表[n + 1] - 表[n]);
}
inline 分数 _反插(const std::vector<分数>& 表, 分数 y) {
    auto it = std::upper_bound(表.begin(), 表.end(), y);
    size_t i = (it == 表.begin()) ? 0 : static_cast<size_t>(it - 表.begin()) - 1;
    if (i > 表.size() - 2) i = 表.size() - 2;
    分数 d = 表[i + 1] - 表[i];
    return static_cast<分数>(i) + (d != 0 ? (y - 表[i]) / d : 0);
}
inline 分数 赤道積度轉黃道(分数 A) {
    A = std::fmod(A, 周天度); if (A < 0) A += 周天度;
    int q = static_cast<int>(A / 象限); 分数 r = A - q * 象限;
    分数 l = (q % 2 == 0) ? _反插(赤道積度(), r) : _插(赤道積度(), r);
    return std::fmod(q * 象限 + l, 周天度);
}
inline const std::vector<宿>& 黃道宿度() {
    static const std::vector<宿> t = {
        {"角", 12.87},
        {"亢", 9.56},
        {"氐", 16.4},
        {"房", 5.48},
        {"心", 6.27},
        {"尾", 17.95},
        {"箕", 9.59},
        {"斗", 23.47},
        {"牛", 6.9},
        {"女", 11.12},
        {"虚", 9.0075},
        {"危", 15.95},
        {"室", 18.32},
        {"壁", 9.34},
        {"奎", 17.87},
        {"婁", 12.36},
        {"胃", 15.81},
        {"昴", 11.08},
        {"畢", 16.5},
        {"觜", 0.05},
        {"參", 10.28},
        {"井", 31.03},
        {"鬼", 2.11},
        {"柳", 13.0},
        {"星", 6.31},
        {"張", 17.79},
        {"翼", 20.09},
        {"軫", 18.75},
    };
    return t;
}
inline 分数 宿周天() { 分数 s = 0; for (auto& x : 黃道宿度()) s += x.度; return s; }
inline std::string 命宿(分数 积) {
    分数 周 = 宿周天();
    积 = std::fmod(积, 周); if (积 < 0) 积 += 周;
    分数 s = 0;
    for (auto& x : 黃道宿度()) {
        if (积 < s + x.度) {
            char buf[64];
            std::snprintf(buf, sizeof buf, "%s%.2f度", x.名, 积 - s);
            return buf;
        }
        s += x.度;
    }
    return "?";
}

inline 分数 入限(分数 黃道積度, bool& 外) {
    分数 L = std::fmod(黃道積度, 周天度); if (L < 0) L += 周天度;
    分数 d = std::fmod(L, 半歲周日);
    外 = !(象限 < L && L < 周天度 - 象限);
    return (d <= 象限) ? d : (半歲周日 - d);
}
inline 分数 半晝分(分数 入盈縮歷定度, bool 盈否) {
    return 半晝夜分(盈否 ? 入盈縮歷定度 : 半歲周日 + 入盈縮歷定度);
}
inline int 差之加減(bool 盈否, 分数 定度, bool 陰, bool 前, bool 南北, bool 中前) {
    bool 甲;
    if (南北) 甲 = (盈否 && 定度 <= 象限) || (!盈否 && 定度 > 象限);
    else {
        甲 = (盈否 && 中前) || (!盈否 && !中前);
    }
    if (甲) return 前 ? (陰 ? -1 : +1) : (陰 ? +1 : -1);
    return 前 ? (陰 ? +1 : -1) : (陰 ? -1 : +1);
}
inline std::vector<交> 交食(int 年, int n = 13, 勘 k = 原文) {
    auto 朔列 = 定朔(年, n, k);
    int 日0; 分数 分0, 閏餘; 分数 积;
    天正經朔(年, 日0, 分0, 閏餘, 积, k);
    分数 交歷0 = 入交(积, 閏餘, 年);
    分数 盈歷0 = 入盈縮(閏餘);
    分数 轉歷0 = 入轉(积, 閏餘, 年);
    std::vector<交> 出;
    for (int i = 0; i < static_cast<int>(朔列.size()); ++i) {
        for (int w = 0; w < 2; ++w) {
            bool 望 = (w == 1);
            分数 步 = 望 ? 交望 : 0.0, 弦步 = 望 ? 弦策 * 2 : 0.0;
            分数 交汎 = std::fmod(交歷0 + i * 朔實 + 步, 交終分);
            if (交汎 < 0) 交汎 += 交終分;
            分数 經总 = 朔列[i].經 + 弦步;
            分数 盈歷 = 盈歷0 + i * 朔實 + 弦步;
            分数 轉歷 = std::fmod(轉歷0 + i * 朔實 + 弦步, 轉終分);
            bool 盈否, 疾否; 分数 行度;
            分数 s = 盈縮差(盈歷, 盈否);
            分数 c = 遲疾差(轉歷, 疾否, 行度);
            分数 改正 = ((盈否 ? s : -s) + (疾否 ? -c : c)) * 820.0 / 朔弦望限行度(轉歷);
            分数 定总 = 經总 + 改正;
            int 定日 = static_cast<int>(定总 / 日周) % 60;
            分数 定分 = std::fmod(定总, 日周);
            分数 距午; std::string 位;
            分数 甚分 = 食甚定分(定分, 望, 距午, 位);
            分数 歷 = std::fmod(盈歷 + 改正 + (甚分 - 定分), 2 * 半歲周);
            if (歷 < 0) 歷 += 2 * 半歲周;
            bool 盈否2; 分数 s2 = 盈縮差(歷, 盈否2);
            分数 定度 = std::fmod(歷 / 日周, 半歲周日) + (盈否2 ? s2 : -s2);
            定度 = std::fmod(定度, 半歲周日); if (定度 < 0) 定度 += 半歲周日;
            分数 交定 = 交定度(交汎, s, 盈否);
            交 r{}; r.月 = i + 1; r.望 = 望; r.日 = 定日; r.定分 = 定分; r.甚分 = 甚分;
            r.交定 = 交定; r.行度 = 行度; r.定度 = 定度; r.所起 = "";
            if (望) {
                bool 陰; std::string 前後; 分数 去 = 月食去交(交定, 陰, 前後);
                r.去交 = 去; r.陰 = 陰; r.前 = (前後 == "前");
                r.食分 = (前後 != "—") ? 食分(去, 陰, true) : 0.0;
                if (r.食分 > 0) {
                    auto f = 月食五限(r.食分, 行度, 甚分);
                    r.初虧 = f.初虧; r.復圓 = f.復圓; r.定用 = f.定用; r.既 = f.既;
                    r.所起 = 食所起(r.食分, 陰, true);
                }
            } else {
                分数 半晝v = 半晝分(定度, 盈否2);
                int nb号, ew号;
                分数 nb = 南北差(定度, 距午, 半晝v, nb号);
                分数 ew = 東西差(定度, 距午, ew号);
                bool 陰0, 前0; 日食去交(交定, 正交, 中交, 陰0, 前0);
                int σn = 差之加減(盈否2, 定度, 陰0, 前0, true, 位 == "中前")  * nb号;
                int σe = 差之加減(盈否2, 定度, 陰0, 前0, false, 位 == "中前") * ew号;
                分数 正交限 = 正交 + σn * nb + σe * ew;
                分数 中交限 = 中交 + σn * nb + σe * ew;
                bool 陰, 前; 分数 去 = 日食去交(交定, 正交限, 中交限, 陰, 前);
                r.去交 = 去; r.陰 = 陰; r.前 = 前;
                r.食分 = 食分(去, 陰, false);
                if (r.食分 > 0) {
                    分数 用 = 定用分(r.食分, 行度, false);
                    r.定用 = 用; r.初虧 = 甚分 - 用; r.復圓 = 甚分 + 用; r.既 = false;
                    r.所起 = 食所起(r.食分, 陰, false);
                }
            }
            出.push_back(r);
        }
    }
    return 出;
}
inline bool 前遲(const std::string& 星, const std::string& 名) {
    if (星 == "木" || 星 == "火") return 名 == "晨遲末";
    if (星 == "土") return 名 == "晨遲";
    if (星 == "金") return 名 == "夕遲末";
    return 名 == "夕遲";
}
inline bool 後遲(const std::string& 星, const std::string& 名) {
    if (星 == "木" || 星 == "火") return 名 == "夕遲初";
    if (星 == "土") return 名 == "夕遲";
    if (星 == "金") return 名 == "晨遲初";
    return 名 == "晨遲";
}

inline 分数 太陽盈縮積(分数 定積日, bool& 盈否) { return 盈縮差(定積日 * 日周, 盈否); }

inline 分数 太陽行度(分数 入歷分) {
    bool a, b; 分数 h = 100.0;
    分数 va = 盈縮差(入歷分 - h, a), vb = 盈縮差(入歷分 + h, b);
    分数 sa = a ? va : -va, sb = b ? vb : -vb;
    return 1.0 + (sb - sa) / (2 * h / 日周);
}
inline 分数 月閏() { return (歲實 - 12 * 朔實) / 12; }
inline std::vector<候位> 逐候(int 年, 勘 k = 原文) {
    分数 候策 = 氣策 / 3;
    int 日0; 分数 分0; 天正冬至(年, 日0, 分0, k);
    分数 总 = static_cast<分数>(日0) * 日周 + 分0;
    std::vector<候位> 出;
    for (auto& g : 七十二候())
        for (int j = 0; j < 3; ++j) {
            出.push_back({g.氣, j, g.候[j],
                          static_cast<int>(总 / 日周) % 紀法, std::fmod(总, 日周)});
            总 += 候策;
        }
    return 出;
}

inline const std::vector<宿>& 赤道宿度() {
    static const std::vector<宿> t = {
        {"角", 12.1},
        {"亢", 9.2},
        {"氐", 16.3},
        {"房", 5.6},
        {"心", 6.5},
        {"尾", 19.1},
        {"箕", 10.4},
        {"斗", 25.2},
        {"牛", 7.2},
        {"女", 11.35},
        {"虚", 8.9575},
        {"危", 15.4},
        {"室", 17.1},
        {"壁", 8.6},
        {"奎", 16.6},
        {"婁", 11.8},
        {"胃", 15.6},
        {"昴", 11.3},
        {"畢", 17.4},
        {"觜", 0.05},
        {"參", 11.1},
        {"井", 33.3},
        {"鬼", 2.2},
        {"柳", 13.3},
        {"星", 6.3},
        {"張", 17.25},
        {"翼", 18.75},
        {"軫", 17.3},
    };
    return t;
}
inline const std::vector<方小計>& 赤道四方小計() {
    static const std::vector<方小計> t = {
        {"東方七宿", 79.2},
        {"北方七宿", 93.8075},
        {"西方七宿", 83.85},
        {"南方七宿", 108.4},
    };
    return t;
}
inline const std::vector<次位>& 黃道十二次() {
    static const std::vector<次位> t = {
        {"危", 12.6491, "娵訾", "亥"},
        {"奎", 1.7363, "降婁", "戌"},
        {"胃", 3.7456, "大梁", "酉"},
        {"畢", 6.8805, "實沈", "申"},
        {"井", 8.3494, "鶉首", "未"},
        {"柳", 3.868, "鶉火", "午"},
        {"張", 15.2606, "鶉尾", "巳"},
        {"軫", 10.0797, "夀星", "辰"},
        {"氐", 1.1452, "大火", "夘"},
        {"尾", 3.0115, "析木", "寅"},
        {"斗", 2.7685, "星紀", "丑"},
        {"女", 2.0638, "玄枵", "子"},
    };
    return t;
}

inline std::pair<std::string, 分数> 命宿於(分数 积, const std::vector<宿>& 表,
                                           const std::string& 起宿 = "", 分数 起度 = 0) {
    分数 周 = 0, 基 = 0, t = 0;
    for (auto& x : 表) 周 += x.度;
    if (!起宿.empty())
        for (auto& x : 表) {
            if (x.名 == 起宿) { 基 = t + 起度; break; }
            t += x.度;
        }
    分数 v = std::fmod(基 + 积, 周); if (v < 0) v += 周;
    t = 0;
    for (auto& x : 表) {
        if (t <= v && v < t + x.度) return {x.名, v - t};
        t += x.度;
    }
    return {表[0].名, v};
}

inline 分数 周天分於(int 年, 勘 k = 原文) {
    long long n = 距算(年);
    分数 v = 每限消長 * static_cast<分数>(n / 消長限年);
    return 年 < 曆元 ? 周天分 - v : 周天分 + v;  // 与歲實反向消長，同原文
}

inline 分数 黃赤道差(int 年, 勘 k = 原文) {
    std::string s; 分数 赤宿度;
    冬至赤道日度(年, s, 赤宿度, k);
    return 赤宿度 - 赤道積度轉黃道(赤宿度);
}

inline 分数 四正定象度(int 年, 勘 k = 原文) {
    return 象限 + (黃赤道差(年, k) - 黃赤道差(年 + 1, k)) / 4;
}

inline 分数 黃道積度於(const std::string& 宿名, 分数 度) {
    分数 s = 0;
    for (auto& x : 黃道宿度()) {
        if (x.名 == 宿名) return s + 度;
        s += x.度;
    }
    return 度;
}

inline 分数 轉定度於(分数 入轉日) {
    int i = static_cast<int>(入轉日);
    if (i < 0) i = 0;
    if (i > 27) i = 27;
    return 轉定度()[i];
}

inline std::vector<std::tuple<std::string, 分数, 分数, 分数>> 赤道宿度_小計校() {
    std::vector<std::tuple<std::string, 分数, 分数, 分数>> 出;
    auto& T = 赤道宿度();
    auto& S = 赤道四方小計();
    for (int i = 0; i < 4; ++i) {
        分数 算 = 0;
        for (int j = 0; j < 7; ++j) 算 += T[i * 7 + j].度;
        出.emplace_back(S[i].方, S[i].載, 算, 算 - S[i].載);
    }
    return 出;
}

// 元史:23118 取辰集時刻所在之日以為定朔。元史:23739 内無中氣者為閏月。
// 朔日整日属新月。比较两朔之间的历日，保留原时分供查算，跨甲子不折回。
// 月序仍从天正經朔起。元史:23413、23429 处暑在七月，冬至在十一月。
// 按冬至起数中气来定月名，不能把第一朔一律当作十一月。
inline std::vector<閏位> 置閏(int 年, int n = 14, 勘 k = 原文) {
    if (n < 2) return {};
    auto 朔 = 定朔(年, n, k);
    // 經朔加閏餘得冬至，跨甲子亦不折回。
    int 朔日; 分数 朔分, 閏餘; 分数 积;
    天正經朔(年, 朔日, 朔分, 閏餘, 积, k);
    分数 总 = static_cast<分数>(朔日) * 日周 + 朔分 + 閏餘;
    std::vector<分数> 氣;
    for (int i = 0; i < 2 * n + 2; ++i) { 氣.push_back(总); 总 += 氣策; }
    auto 日序 = [](分数 分) { return std::floor(分 / 日周); };
    std::vector<閏位> 出;
    for (size_t i = 0; i + 1 < 朔.size(); ++i) {
        int c = 0;
        for (size_t j = 0; j < 氣.size(); j += 2)
            if (日序(朔[i].定) <= 日序(氣[j]) && 日序(氣[j]) < 日序(朔[i + 1].定)) ++c;
        出.push_back({static_cast<int>(i) + 1, c == 0, 朔[i].定, c});
    }
    return 出;
}

struct 月朔 { int 月; bool 閏; 分数 定朔; };

// 正月起至下一个正月前。以冬至、大寒、雨水依次定十一月、十二月、正月。
inline std::vector<月朔> 年内月朔(int 年, 勘 k = 原文) {
    auto 月列 = 置閏(年, 18, k);
    int 日; 分数 分, 閏餘; 分数 积;
    天正經朔(年, 日, 分, 閏餘, 积, k);
    auto 冬至日 = std::floor((日 * 日周 + 分 + 閏餘) / 日周);
    int 中氣數 = 冬至日 < std::floor(月列.front().定朔 / 日周);
    std::vector<月朔> 出;
    for (const auto &位 : 月列) {
        中氣數 += 位.含中氣;
        if (中氣數 >= 15) break;
        if (中氣數 >= 3) 出.push_back({中氣數 - 2, 位.無中氣, 位.定朔});
    }
    return 出;
}

inline std::vector<std::tuple<std::string, 分数, 分数, 分数>>
黃道宿度_異表校(int 年 = 曆元, 勘 k = 原文) {
    auto 推 = 推黃道宿度(年, k);
    std::vector<std::tuple<std::string, 分数, 分数, 分数>> 出;
    for (auto& x : 黃道宿度()) {
        分数 p = 0;
        for (auto& t : 推) if (t.first == x.名) { p = t.second; break; }
        出.emplace_back(x.名, p, x.度, p - x.度);
    }
    return 出;
}

inline 分数 帶食既(分数 食甚分, 分数 日出入分, 分数 既内分, 分数 既外分) {
    if (既外分 <= 0) return 0;
    分数 差 = std::fabs(食甚分 - 日出入分), v = (既内分 - 差) * 10 / 既外分;
    if (v > 10) return 0;
    return std::max(10 - v, 0.0);
}

inline std::vector<std::tuple<int, 分数, 分数>>
立成(三次差 三, int n, 分数 步 = 1.0, 分数 号 = -1.0) {
    分数 h = 步;
    分数 加分立差 = 号 * 三.立差 * 6 * h * h * h;
    分数 平立合差 = 号 * (三.平差 * 2 * h * h + 三.立差 * 6 * h * h * h);
    分数 加分 = 三.定差 * h + 号 * (三.平差 * h * h + 三.立差 * h * h * h);
    分数 積 = 0;
    std::vector<std::tuple<int, 分数, 分数>> 出;
    for (int i = 0; i <= n; ++i) {
        出.emplace_back(i, 加分, 積);
        積 += 加分; 加分 += 平立合差; 平立合差 += 加分立差;
    }
    return 出;
}

inline 分数 立成_验(三次差 三, int n, 分数 步 = 1.0, 分数 号 = -1.0) {
    分数 mx = 0;
    for (auto& t : 立成(三, n, 步, 号)) {
        分数 x = std::get<0>(t) * 步;
        分数 f = (三.定差 + 号 * (三.立差 * x + 三.平差) * x) * x;
        mx = std::max(mx, std::fabs(std::get<2>(t) - f));
    }
    return mx;
}

inline void 天正冬至(int 年, int& 日, 分数& 分, 勘 k) {
    分数 积 = 中積(年, k);
    分数 余;
    if (年 <= 曆元) {
        余 = py模(旬周 - py模(积 - 氣應, 旬周), 旬周);  // 原文 整数 % → 今修 浮点 py模
    } else {
        余 = py模(积 + 氣應, 旬周);  // 原文 整数 % → 今修 浮点 py模
    }

    日 = static_cast<int>(std::floor(余 / 日周));
    分 = py模(余, 日周);  // 原文 余 − 日·日周（整数）→ 今修 浮点
}

inline std::vector<std::pair<int, 分数>> 次氣(int 年, int n = 24, 勘 k = 原文) {
    int 日; 分数 分;
    天正冬至(年, 日, 分, k);

    分数 总 = static_cast<分数>(日) * 日周 + 分;
    std::vector<std::pair<int, 分数>> 出;
    for (int i = 0; i < n; ++i) {
        出.emplace_back(static_cast<int>(std::fmod(std::floor(总 / 日周), 紀法)),
                        std::fmod(总, 日周));

        总 += 氣策;
    }
    return 出;
}

inline void 天正經朔(int 年, int& 日, 分数& 分, 分数& 閏餘, 分数& 积, 勘 k) {  // 积 原文 long long → 今修 分数
    积 = 中積(年, k);

    分数 余;
    if (年 <= 曆元) {
        分数 t = std::fmod(积 - 閏應, 朔實);
        if (t < 0) t += 朔實;
        閏餘 = std::fmod(朔實 - t, 朔實);
        if (閏餘 < 0) 閏餘 += 朔實;

        分数 冬 = py模(旬周 - py模(积 - 氣應, 旬周), 旬周);  // 原文 整数 % → 今修 浮点 py模
        余 = std::fmod(冬 - 閏餘, static_cast<分数>(旬周));

    } else {
        分数 通積 = 积 + 氣應;

        閏餘 = std::fmod(积 + 閏應, 朔實);

        余 = std::fmod(通積 - 閏餘, static_cast<分数>(旬周));
    }
    if (余 < 0) 余 += 旬周;

    日 = static_cast<int>(余 / 日周);
    分 = 余 - static_cast<分数>(日) * 日周;
}

inline std::optional<分数> 沒日(分数 氣日, 分数 氣分) {
    if (氣分 < 沒限) return std::nullopt;

    return 氣日 + (氣策 - 氣分 * 15) / 氣盈;
}

inline std::optional<分数> 滅日(分数 經朔日, 分数 朔分) {
    if (朔分 > 朔虚) return std::nullopt;

    return 經朔日 + 朔分 * 30 / 朔虚;
}

inline std::vector<用事> 五行用事(int 年, 勘 k = 原文) {
    int 日0; 分数 分0; 天正冬至(年, 日0, 分0, k);
    分数 基 = static_cast<分数>(日0) * 日周 + 分0;
    struct { const char* 名; const char* 行; int i; bool 土; } 表[] = {
        {"立春","木",3,false},{"立夏","火",9,false},{"立秋","金",15,false},{"立冬","水",21,false},
        {"大寒後土","土",2,true},{"穀雨後土","土",8,true},{"大暑後土","土",14,true},{"霜降後土","土",20,true}};

    std::vector<用事> 出;
    for (auto& x : 表) {
        分数 总 = 基 + 氣策 * x.i - (x.土 ? 土王策 : 0.0);
        出.push_back({x.名, x.行, static_cast<int>(总 / 日周) % 紀法, std::fmod(总, 日周)});
    }
    return 出;
}

inline std::vector<分数> 中氣去經朔(int 年, int n = 13, 勘 k = 原文) {
    int 日; 分数 分, 閏餘; 分数 积;
    天正經朔(年, 日, 分, 閏餘, 积, k);

    std::vector<分数> 出; 分数 v = 閏餘;
    for (int i = 0; i < n; ++i) {
        出.push_back(v / 日周);

        v = std::fmod(v + 月閏(), 朔實);
    }
    return 出;
}

inline std::string 刻时(分数 分) {
    static const char* 支[12] = {"子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥"};
    分数 v = 分 * 12;

    int 辰數 = static_cast<int>(v / 辰法);

    分数 餘 = v - static_cast<分数>(辰數) * 辰法;
    const char* 初正 = "正";
    if (餘 >= 半辰法) { 辰數 += 1; 餘 -= 半辰法; 初正 = "初"; }

    int 刻 = static_cast<int>(餘 / 刻法 + 0.5);

    return std::string(支[((辰數 % 12) + 12) % 12]) + 初正 + std::to_string(刻) + "刻";
}

inline 分数 入盈縮(分数 閏餘) { return 2 * 半歲周 - 閏餘; }

inline 分数 盈縮差(分数 入歷分, bool& 盈否) {
    分数 分 = std::fmod(入歷分, 2 * 半歲周);
    if (分 < 0) 分 += 2 * 半歲周;
    盈否 = (分 < 半歲周);

    分数 x   = 盈否 ? 分 : 分 - 半歲周;
    分数 lim = 盈否 ? 盈初縮末限 : 縮初盈末限;
    const 三次差& p = (盈否 == (x <= lim)) ? 盈 : 縮;
    分数 L = (x <= lim ? x : 半歲周 - x) / 10000.0;

    return (p.定差 - (p.立差 * L + p.平差) * L) * L / 1e8;
}

inline 分数 盈縮差_又術(分数 入歷分, bool& 盈否) {
    分数 分 = std::fmod(入歷分, 2 * 半歲周);
    if (分 < 0) 分 += 2 * 半歲周;
    盈否 = (分 < 半歲周);
    分数 x = 盈否 ? 分 : 分 - 半歲周;
    分数 lim = 盈否 ? 盈初縮末限 : 縮初盈末限;
    三次差 p = (盈否 == (x <= lim)) ? 盈 : 縮;
    分数 L = (x <= lim ? x : 半歲周 - x) / 日周;
    int n = static_cast<int>(L);
    auto t = 立成(p, n + 2);
    return (std::get<2>(t[n]) + std::get<1>(t[n]) * (L - n)) / 1e8;
}

inline 分数 冬至赤道日度(int 年, std::string& 宿出, 分数& 宿度, 勘 k) {
    分数 积 = 中積(年, k), 周 = 周天分於(年, k), 余;
    if (年 <= 曆元) 余 = py模(周 - py模(积 - 周應, 周), 周);  // 原文 整数 % → 今修 浮点 py模
    else            余 = py模(积 + 周應, 周);
    分数 度 = 余 / 日周;
    auto r = 命宿於(度, 赤道宿度(), "虚", 6.0);
    宿出 = r.first; 宿度 = r.second;
    return 度;
}

inline std::vector<std::tuple<std::string, std::string, 分数>>
四正赤道日度(int 年, 勘 k = 原文) {
    static const char* 正名[4] = {"冬至", "春正", "夏至", "秋正"};
    std::string s; 分数 d;
    分数 冬 = 冬至赤道日度(年, s, d, k);

    std::vector<std::tuple<std::string, std::string, 分数>> 出;
    for (int i = 0; i < 4; ++i) {
        auto r = 命宿於(冬 + i * 象限, 赤道宿度(), "虚", 6.0);

        出.emplace_back(正名[i], r.first, r.second);
    }
    return 出;
}

inline std::vector<std::pair<std::string, 分数>> 四正赤道宿積度(int 年, 勘 k = 原文) {
    std::string 冬宿; 分数 冬宿度;
    冬至赤道日度(年, 冬宿, 冬宿度, k);
    auto& T = 赤道宿度();
    size_t i0 = 0;
    for (size_t i = 0; i < T.size(); ++i) if (T[i].名 == 冬宿) { i0 = i; break; }
    分数 s = T[i0].度 - 冬宿度;

    std::vector<std::pair<std::string, 分数>> 出;
    for (size_t i = 1; i <= 28; ++i) {
        size_t j = (i0 + i) % 28;
        出.emplace_back(T[j].名, s);
        s += T[j].度;
    }
    return 出;
}

inline std::vector<std::pair<std::string, 分数>> 推黃道宿度(int 年, 勘 k) {
    auto 積 = 四正赤道宿積度(年, k);
    std::vector<分数> 黃積;
    for (auto& x : 積) 黃積.push_back(赤道積度轉黃道(x.second));
    std::vector<std::pair<std::string, 分数>> 出;
    for (size_t i = 0; i < 28; ++i) {
        分数 v = std::fmod(黃積[(i + 1) % 28] - 黃積[i], 周天度);
        if (v < 0) v += 周天度;
        出.emplace_back(積[i].first, v);
    }
    return 出;
}

inline 分数 冬至加時黃道日度(int 年, std::string& 宿出, 勘 k = 原文) {
    分数 赤宿度;
    冬至赤道日度(年, 宿出, 赤宿度, k);

    return 赤道積度轉黃道(赤宿度);
}

inline std::vector<std::tuple<std::string, std::string, 分数>>
四正加時黃道日度(int 年, 分数& 定象, 勘 k = 原文) {
    static const char* 正名[4] = {"冬至", "春正", "夏至", "秋正"};
    std::string s;
    分数 黃宿度 = 冬至加時黃道日度(年, s, k);

    分数 基 = 黃道積度於(s, 黃宿度);
    定象 = 四正定象度(年, k);
    std::vector<std::tuple<std::string, std::string, 分数>> 出;
    for (int i = 0; i < 4; ++i) {
        auto r = 命宿於(基 + i * 定象, 黃道宿度());
        出.emplace_back(正名[i], r.first, r.second);
    }
    return 出;
}

inline std::vector<std::tuple<std::string, 分数, 分数, 分数>>
四正晨前夜半日度(int 年, 勘 k = 原文) {
    分数 定象;
    auto 四正 = 四正加時黃道日度(年, 定象, k);
    auto 氣 = 次氣(年, 24, k);
    std::vector<std::tuple<std::string, 分数, 分数, 分数>> 出;
    for (int i = 0; i < 4; ++i) {
        分数 總 = static_cast<分数>(氣[i * 6].first) * 日周 + 氣[i * 6].second, 定總;

        if (i % 2 == 0) 定總 = 總;
        else {
            bool 盈否; 分数 差 = 盈縮差(i * 6.0 * 氣策, 盈否);
            定總 = 盈否 ? 總 - 差 * 日周 : 總 + 差 * 日周;
        }
        分数 日下分 = std::fmod(定總, static_cast<分数>(日周));
        if (日下分 < 0) 日下分 += 日周;

        分数 加時 = 黃道積度於(std::get<1>(四正[i]), std::get<2>(四正[i]));
        分数 夜半 = 加時 - 日下分 * 太陽行度(std::fmod(定總, 2 * 半歲周)) / 日周;

        出.emplace_back(std::get<0>(四正[i]), 定總 / 日周, 日下分, 夜半);
    }
    return 出;
}

inline std::vector<分数> 逐日夜半黃道日度(分数 起夜半度, int 相距日, 分数 相距度,
                                          const std::vector<分数>& 行度率) {
    std::vector<分数> 出;
    if (相距日 <= 0) return 出;

    分数 累 = 0;
    for (int k = 0; k < 相距日; ++k) 累 += 行度率[k];
    分数 日差 = (相距度 - 累) / 相距日;

    分数 度 = 起夜半度;
    for (int k = 0; k < 相距日; ++k) {
        分数 r = std::fmod(度, 周天度); if (r < 0) r += 周天度;
        出.push_back(r);
        度 += 行度率[k] + 日差;
    }
    return 出;
}

inline 分数 每日午中黃道日度(分数 晨前夜半黃道日度, 分数 行定度) {
    return 晨前夜半黃道日度 + 行定度 / 2;

}

inline 分数 每日午中黃道積度(分数 二至加時黃道日度, 分数 午中黃道日度) {
    分数 v = std::fmod(午中黃道日度 - 二至加時黃道日度, 周天度);
    return v < 0 ? v + 周天度 : v;
}
inline 分数 黃道積度轉赤道(分数 L) {
    L = std::fmod(L, 周天度); if (L < 0) L += 周天度;
    int q = static_cast<int>(L / 象限); 分数 r = L - q * 象限;

    分数 a = (q % 2 == 0) ? _插(赤道積度(), r) : _反插(赤道積度(), r);

    return std::fmod(q * 象限 + a, 周天度);
}

inline 分数 入十二次時刻(分数 入次積度, 分数 晨前夜半日度, 分数 日行定度,
                         std::string& 辰刻) {
    分数 分 = (入次積度 - 晨前夜半日度) * 日周 / 日行定度;
    辰刻 = 刻时(分);
    return 分;
}

inline 分数 入轉(分数 积, 分数 閏餘, int 年) {  // 积 原文 long long → 今修 分数
    分数 v;
    if (年 <= 曆元) {
        v = std::fmod(static_cast<分数>(积) + 閏餘 - 轉應, 轉終分);
        if (v < 0) v += 轉終分;
        v = std::fmod(轉終分 - v, 轉終分);
    } else {
        v = std::fmod(static_cast<分数>(积) + 轉應 - 閏餘, 轉終分);
    }
    if (v < 0) v += 轉終分;
    return v;
}

inline 分数 遲疾差(分数 入轉分, bool& 疾否, 分数& 行度) {
    分数 转 = std::fmod(入轉分, 轉終分);
    if (转 < 0) 转 += 轉終分;
    疾否 = (转 < 轉中);
    分数 歷 = 疾否 ? 转 : 转 - 轉中;

    分数 L  = 歷 / 日周 * 限數;
    分数 Lx = (L <= 初限) ? L : (中限 - L);
    const auto& t = 轉定度();
    int i = static_cast<int>(转 / 日周);
    if (i < 0) i = 0;
    if (i > 27) i = 27;
    行度 = t[static_cast<size_t>(i)];
    return (遲疾.定差 - (遲疾.立差 * Lx + 遲疾.平差) * Lx) * Lx / 1e8;
}

inline 分数 遲疾差_又術(分数 入轉分, bool& 疾否) {
    分数 转 = std::fmod(入轉分, 轉終分);
    if (转 < 0) 转 += 轉終分;
    疾否 = (转 < 轉中);
    分数 歷 = 疾否 ? 转 : 转 - 轉中;
    分数 L = 歷 / 日周 * 限數;
    分数 Lx = (L <= 初限) ? L : (中限 - L);
    int n = static_cast<int>(Lx);
    auto t = 立成(遲疾, n + 2);
    return (std::get<2>(t[n]) + std::get<1>(t[n]) * (Lx - n)) / 1e8;
}
inline std::vector<朔> 定朔(int 年, int n, 勘 k) {
    int 日; 分数 分, 閏餘; 分数 积;
    天正經朔(年, 日, 分, 閏餘, 积, k);
    分数 盈歷 = 入盈縮(閏餘);
    分数 轉歷 = 入轉(积, 閏餘, 年);
    分数 經总 = static_cast<分数>(日) * 日周 + 分;
    std::vector<朔> 出;
    for (int i = 0; i < n; ++i) {
        bool 盈否, 疾否; 分数 行度;
        分数 s = 盈縮差(盈歷, 盈否);
        分数 c = 遲疾差(轉歷, 疾否, 行度);

        分数 sv = 盈否 ?  s : -s;
        分数 cv = 疾否 ? -c :  c;

        分数 改正 = (sv + cv) * 820.0 / 朔弦望限行度(轉歷);

        出.push_back({ 經总, 經总 + 改正, s, c, 行度, 改正, 盈否, 疾否 });
        經总 += 朔實; 盈歷 += 朔實;
        轉歷 = std::fmod(轉歷 + 朔實, 轉終分);
    }
    return 出;
}

inline std::vector<std::tuple<int, 分数, std::string, 分数, std::string, 分数>>
定朔弦望加時日月度(int 年, int n = 13, 勘 k = 原文) {
    std::string 冬宿;
    分数 黃宿度 = 冬至加時黃道日度(年, 冬宿, k);
    分数 基 = 黃道積度於(冬宿, 黃宿度);
    int 日0; 分数 分0, 閏餘; 分数 积;
    天正經朔(年, 日0, 分0, 閏餘, 积, k);
    分数 盈歷 = 入盈縮(閏餘);
    auto 朔 = 定朔(年, n, k);
    std::vector<std::tuple<int, 分数, std::string, 分数, std::string, 分数>> 出;
    for (int i = 0; i < n; ++i) {
        bool 盈否;
        分数 入歷 = 盈歷 + 朔[i].改正;
        分数 差 = 盈縮差(入歷, 盈否);
        分数 中積 = std::fmod(入歷, 2 * 半歲周);
        if (中積 < 0) 中積 += 2 * 半歲周;
        分数 定積 = 中積 / 日周 + (盈否 ? 差 : -差);
        分数 v = std::fmod(基 + 定積, 周天度);
        if (v < 0) v += 周天度;
        auto r = 命宿於(v, 黃道宿度());
        出.emplace_back(i, 定積, r.first, r.second, r.first, r.second);
        盈歷 += 朔實;
    }
    return 出;
}

inline 分数 定朔弦望加時赤道月度(分数 黃道月行定積度, int 年,
                                 std::string& 宿, 分数& 宿度, 勘 k = 原文) {
    分数 赤定積 = 黃道積度轉赤道(黃道月行定積度), d;
    std::string s;
    分数 冬赤 = 冬至赤道日度(年, s, d, k);
    auto r = 命宿於(冬赤 + 赤定積, 赤道宿度(), "虚", 6.0);
    宿 = r.first; 宿度 = r.second;
    return 赤定積;
}

inline void 朔後平交(分数 积, 分数 閏餘, int 年, 分数& 平交日, 分数& 平交入轉) {
    分数 交汎 = 入交(积, 閏餘, 年);
    平交日 = (交終分 - 交汎) / 日周;
    平交入轉 = std::fmod(入轉(积, 閏餘, 年) + 平交日 * 日周, 轉終分);
    if (平交入轉 < 0) 平交入轉 += 轉終分;
}
inline void 正交日辰(int 年, int& 日辰, 分数& 分, 分数& 平交日, 勘 k = 原文) {
    int 日; 分数 分0, 閏餘; 分数 积;
    天正經朔(年, 日, 分0, 閏餘, 积, k);
    分数 平交入轉; 朔後平交(积, 閏餘, 年, 平交日, 平交入轉);
    bool 疾否; 分数 行度;
    分数 c = 遲疾差(平交入轉, 疾否, 行度);
    分数 改 = (疾否 ? -c : c) * 限分 / 遲疾限下行度(行度);
    分数 总 = static_cast<分数>(日) * 日周 + 分0 + 平交日 * 日周 + 改;
    日辰 = static_cast<int>(总 / 日周) % 紀法;
    分 = std::fmod(总, 日周);
}
inline 分数 正交黃道月度(int 年, 分数& 距後度, 勘 k = 原文) {
    int 日; 分数 分, 閏餘; 分数 积;
    天正經朔(年, 日, 分, 閏餘, 积, k);
    分数 平交日, 平交入轉; 朔後平交(积, 閏餘, 年, 平交日, 平交入轉);
    分数 經朔中積 = 入盈縮(閏餘) / 日周;
    距後度 = 平交日 * 月平行;
    分数 v = std::fmod(經朔中積 + 距後度, 周天度);
    return v < 0 ? v + 周天度 : v;
}
inline 分数 正交二至後限(分数 冬至距正交積度, bool& 冬至後) {
    分数 d = std::fmod(冬至距正交積度, 周天度); if (d < 0) d += 周天度;
    冬至後 = (d <= 半歲周日);
    分数 v = 冬至後 ? d : (d - 半歲周日);
    return (v <= 象限) ? v : (半歲周日 - v);
}
inline void 定差距差定限度(分数 初末限, bool 冬至後, 分数& 定差, 分数& 距差, 分数& 定限度) {
    定差 = 初末限 * 14.66 / 象限;
    距差 = 14.66 - 定差;
    分数 v = 24.0 * 定差 / 14.66;
    定限度 = 冬至後 ? (98.0 - v) : (98.0 + v);
}

inline std::vector<std::tuple<std::string, std::string, 分数>>
四正赤道宿度(int 年, 勘 k = 原文) {
    return 四正赤道日度(年, k);
}

inline 分数 月離赤道正交宿度(int 年, std::string& 宿出, 分数& 宿度,
                             std::string& 正, bool& 在初, 分数& 距差, 勘 k = 原文) {
    分数 距後度, 黃道正交 = 正交黃道月度(年, 距後度, k);
    分数 d = std::fmod(黃道正交, 周天度); if (d < 0) d += 周天度;
    bool 冬至後 = (d <= 半歲周日);
    分数 v = 冬至後 ? d : d - 半歲周日;
    在初 = (v <= 象限);
    分数 限 = 正交二至後限(黃道正交, 冬至後), 定差, 定限度;
    定差距差定限度(限, 冬至後, 定差, 距差, 定限度);
    std::string s; 分数 冬宿度;
    分数 基 = 冬至赤道日度(年, s, 冬宿度, k) + (冬至後 ? 1 : 3) * 象限;
    分数 积 = 冬至後 ? (在初 ? 基 + 距差 : 基 - 距差)
                     : (在初 ? 基 - 距差 : 基 + 距差);
    正 = 冬至後 ? "春正" : "秋正";
    auto r = 命宿於(积, 赤道宿度(), "虚", 6.0);
    宿出 = r.first; 宿度 = r.second;
    return 积;
}

inline std::vector<std::tuple<std::string, 分数, std::string, 分数>>
正交後赤道宿積度(int 年, 勘 k = 原文) {
    static const char* 交名[4] = {"正交後", "半交後", "中交後", "半交後"};
    std::string 宿, 正; 分数 宿度, 距差; bool 在初;
    月離赤道正交宿度(年, 宿, 宿度, 正, 在初, 距差, k);
    auto& T = 赤道宿度();
    size_t i0 = 0;
    for (size_t i = 0; i < T.size(); ++i) if (T[i].名 == 宿) { i0 = i; break; }
    分数 s = T[i0].度 - 宿度;
    std::vector<std::tuple<std::string, 分数, std::string, 分数>> 出;
    for (size_t i = 1; i <= 28; ++i) {
        size_t j = (i0 + i) % 28;
        int 段 = static_cast<int>(s / 象限);
        分数 交後 = s - 段 * 象限;
        bool 初 = (交後 <= 半象);
        分数 L = 初 ? 交後 : 象限 - 交後;
        出.emplace_back(T[j].名, s, 交名[段 % 4], 初 ? L : -L);
        s += T[j].度;
    }
    return 出;
}
inline 分数 白道出入赤道(分数 定差, bool 冬至後, 分数& 白定差) {
    分数 v = 定差 * 25.0 / 61.0;
    分数 内外度 = 冬至後 ? (23.90 - v) : (23.90 + v);
    白定差 = 内外度 / 周天六之一;
    return 内外度;
}
inline 分数 白道去極度(分数 交後初末限, 分数 白定差, bool 正交後, 分数& 内外度) {
    分数 白道積 = 象限 - 交後初末限;
    const auto& t = 積差();
    size_t n = static_cast<size_t>(白道積 < 0 ? 0 : 白道積);
    if (n > t.size() - 2) n = t.size() - 2;
    分数 差率 = t[n + 1] - t[n];
    分数 積 = t[n] + (白道積 - static_cast<分数>(n)) * 差率;
    内外度 = (周天六之一 - 積) * 白定差;
    return 正交後 ? (象限 + 内外度) : (象限 - 内外度);
}

inline std::vector<std::tuple<std::string, 分数, 分数>>
每交白道積度及宿次(int 年, 勘 k = 原文) {
    分数 距後, 定差, 距差, 定限度;
    分数 黃道正交 = 正交黃道月度(年, 距後, k);
    bool 冬至後;
    分数 限 = 正交二至後限(黃道正交, 冬至後);
    定差距差定限度(限, 冬至後, 定差, 距差, 定限度);
    auto 積 = 正交後赤道宿積度(年, k);
    std::vector<分数> 定積;
    for (auto& t : 積) {
        分数 L = std::fabs(std::get<3>(t)), d = (定限度 - L) * L / 1000.0;
        bool 加 = (std::get<2>(t) == "正交後" || std::get<2>(t) == "中交後");
        定積.push_back(加 ? std::get<1>(t) + d : std::get<1>(t) - d);
    }
    std::vector<std::tuple<std::string, 分数, 分数>> 出;
    for (size_t i = 0; i < 28; ++i) {
        分数 v = std::fmod(定積[(i + 1) % 28] - 定積[i], 周天度);
        if (v < 0) v += 周天度;
        出.emplace_back(std::get<0>(積[i]), 定積[i], v);
    }
    return 出;
}

inline 分数 定朔弦望加時白道月度(分数 月離赤道正交積度, 分数 加時赤道月度,
                                 分数 定限度, 分数& 定差, std::string& 名, 分数& 限) {
    static const char* 交名[4] = {"正交後", "半交後", "中交後", "半交後"};
    分数 正交後 = std::fmod(加時赤道月度 - 月離赤道正交積度, 周天度);
    if (正交後 < 0) 正交後 += 周天度;
    int 段 = static_cast<int>(正交後 / 象限);
    分数 交後 = 正交後 - 段 * 象限;
    名 = 交名[段 % 4];
    bool 在初 = (交後 <= 半象);
    分数 L = 在初 ? 交後 : 象限 - 交後;
    定差 = (定限度 - L) * L / 1000.0;
    bool 加 = (名 == "正交後" || 名 == "中交後");
    分数 定積 = 加 ? 正交後 + 定差 : 正交後 - 定差;
    限 = 在初 ? L : -L;
    分数 r = std::fmod(月離赤道正交積度 + 定積, 周天度);
    return r < 0 ? r + 周天度 : r;
}

inline std::tuple<分数, 分数, 分数, 分数>
定朔弦望夜半晨昏入轉(分数 經朔入轉, 分数 加減差, 分数 日下分, 分数 晨分, 分数 昏分) {
    auto 正 = [](分数 v) { v = std::fmod(v, 轉終分); return v < 0 ? v + 轉終分 : v; };
    分数 加時 = 正(經朔入轉 + 加減差), 夜半 = 正(加時 - 日下分);
    return {加時, 夜半, 正(夜半 + 晨分), 正(夜半 + 昏分)};
}

inline 分数 夜半月度(分数 日下分, 分数 入轉日, 分数 加時定積度) {
    return 加時定積度 - 日下分 * 轉定度於(入轉日) / 日周;
}

inline 分数 晨昏月度(分数 晨昏分, 分数 夜半入轉日, 分数 夜半定積度) {
    return 夜半定積度 + 晨昏分 * 轉定度於(夜半入轉日) / 日周;
}

inline std::vector<分数> 逐日晨昏白道宿次(分数 起晨昏度, int 相距日, 分数 相距度,
                                          分数 起入轉日) {
    std::vector<分数> 出;
    if (相距日 <= 0) return 出;
    std::vector<分数> 轉;
    分数 和 = 0;
    for (int k = 0; k < 相距日; ++k) { 轉.push_back(轉定度於(起入轉日 + k)); 和 += 轉[k]; }
    分数 日差 = (相距度 - 和) / 相距日, 度 = 起晨昏度;
    for (int k = 0; k < 相距日; ++k) {
        分数 r = std::fmod(度, 周天度); if (r < 0) r += 周天度;
        出.push_back(r);
        度 += 轉[k] + 日差;
    }
    return 出;
}

inline 分数 去極度(分数 黃道積度, 分数& δ, bool& 外) {
    分数 限 = 入限(黃道積度, 外);

    const auto& t = 內外度();
    δ = (限 < 91) ? _插(t, 限) : t.back() * (91.3125 - 限) / 0.3125;
    if (δ < 0) δ = 0;

    return 外 ? (象限 + δ) : (象限 - δ);
}
inline 分数 半晝夜分(分数 黃道積度) {
    bool 外; 分数 限 = 入限(黃道積度, 外);
    const auto& t = 外 ? 冬晝() : []() -> const std::vector<分数>& {
        static std::vector<分数> 夏;
        if (夏.empty()) for (auto v : 冬晝()) 夏.push_back(半日周 - v);
        return 夏; }();
    if (限 < 91) return _插(t, 限);
    return t.back() + (t.back() - t[t.size() - 2]) * (限 - 91);
}
inline void 日出入晨昏(分数 半夜分, 分数& 日出, 分数& 日入, 分数& 晨, 分数& 昏) {
    日出 = 半夜分; 日入 = 日周 - 日出; 晨 = 日出 - 昏明; 昏 = 日入 + 昏明;
}
inline void 晝夜刻(分数 半夜分, 分数& 晝, 分数& 夜) {
    夜 = 半夜分 * 2 / 100.0; 晝 = 100.0 - 夜;
}
inline void 更點率(分数 晨分, 分数& 更率, 分数& 點率) {
    更率 = 晨分 * 2 / 5.0; 點率 = 更率 / 5.0;
}
inline std::string 更點辰刻(int 更, int 點, 分数 昏分, 分数 更率, 分数 點率) {
    分数 v = std::fmod(昏分 + (更 - 1) * 更率 + (點 - 1) * 點率, 日周);
    if (v < 0) v += 日周;
    return 刻时(v);
}
inline void 距中度更差度(分数 晨分, 分数& 距中分, 分数& 距中度, 分数& 更差度) {
    距中分 = 日周 / 2.0 - 晨分;

    距中度 = 距中分 * 恒星日度 / 日周;

    更差度 = (半恒星日度 - 距中度) * 2 / 5;
}

inline std::vector<std::pair<std::string, std::string>>
昏明五更中星(分数 晨分, 分数 午中赤道日度) {
    分数 距中分, 距中度, 更差度;
    距中度更差度(晨分, 距中分, 距中度, 更差度);
    std::vector<std::pair<std::string, std::string>> 出;
    分数 v = 午中赤道日度 + 距中度;
    const char* 名[6] = {"昏", "1更", "2更", "3更", "4更", "曉"};
    for (int g = 0; g < 6; ++g) {
        auto r = 命宿於(v, 赤道宿度(), "虚", 6.0);
        char buf[64];
        std::snprintf(buf, sizeof buf, "%s%.2f度", r.first.c_str(), r.second);
        出.emplace_back(名[g], buf);
        v += 更差度;
    }
    return 出;
}
inline void 九服漏刻(分数 去赤道内外度, 分数 至夜刻, 分数& 夜刻, 分数& 晝刻, 分数& 至差刻) {
    至差刻 = std::fabs(至夜刻 - 50.0);

    分数 v = 去赤道内外度 * 至差刻 * 10 / 239.0;
    夜刻 = 50.0 + (去赤道内外度 >= 0 ? -v : std::fabs(v));
    晝刻 = 100.0 - 夜刻;
}

inline 分数 入交(分数 积, 分数 閏餘, int 年) {  // 积 原文 long long → 今修 分数
    分数 v;
    if (年 <= 曆元) {
        v = std::fmod(static_cast<分数>(积) + 閏餘 - 交應, 交終分);
        if (v < 0) v += 交終分;
        v = std::fmod(交終分 - v, 交終分);
    } else {
        v = std::fmod(static_cast<分数>(积) + 交應 - 閏餘, 交終分);
    }
    if (v < 0) v += 交終分;
    return v;
}

inline std::pair<分数, 分数> 定朔望夜半入交(分数 入交汎日, 分数 經朔望小餘, bool 大月) {
    auto 正 = [](分数 v) { v = std::fmod(v, 交終分); return v < 0 ? v + 交終分 : v; };
    分数 夜半 = 正(入交汎日 - 經朔望小餘);
    return {夜半, 正(夜半 + (大月 ? 2.0 : 1.0) * 日周 + 7877.76)};
}
inline 分数 交定度(分数 入交分, 分数 盈縮, bool 盈否) {
    分数 交常 = (入交分 / 日周) * 月平行;

    分数 v = std::fmod(交常 + (盈否 ? 盈縮 : -盈縮), 交終度);
    if (v < 0) v += 交終度;
    return v;
}
inline 分数 食甚定分(分数 定分, bool 月食, 分数& 距午, std::string& 位) {
    if (!月食) {
        bool 中前 = 定分 < 日周 / 2.0;
        分数 x = 中前 ? (日周 / 2.0 - 定分) : (定分 - 日周 / 2.0);

        分数 時差 = (x * (日周 / 2.0 - x)) / 100.0 / 96.0;
        距午 = x + 時差; 位 = 中前 ? "中前" : "中後";
        分数 甚 = std::fmod(中前 ? 定分 - 時差 : 定分 + 時差, 日周);
        return 甚 < 0 ? 甚 + 日周 : 甚;
    }
    分数 q = 日周 / 4.0, x;
    if (定分 <= q)            { x = 定分;              位 = "卯前"; }
    else if (定分 <= 日周/2.0) { x = 日周/2.0 - 定分;    位 = "卯後"; }
    else if (定分 <= 3 * q)   { x = 定分 - 日周/2.0;    位 = "酉前"; }
    else                      { x = 日周 - 定分;        位 = "酉後"; }
    分数 時差 = (x * x) / 100.0 / 478.0;
    距午 = x + 時差;
    bool 子後 = 定分 < 日周 / 2.0;
    分数 甚 = std::fmod(子後 ? 定分 + 時差 : 定分 - 時差, 日周);
    return 甚 < 0 ? 甚 + 日周 : 甚;
}
inline 分数 南北差(分数 定度, 分数 距午定分, 分数 半晝, int& 号) {
    分数 L = (定度 <= 象限) ? 定度 : (半歲周日 - 定度);
    分数 汎 = 4.46 - (L * L) / 1870.0;

    分数 減 = (半晝 != 0) ? 汎 * 距午定分 / 半晝 : 0.0;
    if (減 <= 汎) { 号 = +1; return 汎 - 減; }
    号 = -1; return 減 - 汎;
}
inline 分数 東西差(分数 定度, 分数 距午定分, int& 号) {
    分数 汎 = (定度 * (半歲周日 - 定度)) / 1870.0;
    分数 定 = 汎 * 距午定分 / (日周 / 4.0);
    if (定 > 汎) { 号 = +1; return 2 * 汎 - 定; }
    号 = +1; return 定;
}
inline 分数 日食去交(分数 交定, 分数 正交限, 分数 中交限, bool& 陰, bool& 前) {
    分数 a = (交定 <= 中交限) ? (中交限 - 交定) : (交定 - 中交限);
    bool a陰 = !(交定 <= 中交限), a前 = (交定 <= 中交限);
    分数 正定 = (交定 <= 7.0) ? 交定 + 交終度 : 交定;
    分数 b = (正定 <= 正交限) ? (正交限 - 正定) : (正定 - 正交限);
    bool b陰 = (正定 <= 正交限), b前 = (正定 <= 正交限);
    if (a <= b) { 陰 = a陰; 前 = a前; return a; }
    陰 = b陰; 前 = b前; return b;
}
inline 分数 月食去交(分数 交定, bool& 陰, std::string& 前後) {
    陰 = !(交定 <= 交中度);
    分数 v = 陰 ? (交定 - 交中度) : 交定;
    if (v <= 後準) { 前後 = "後"; return v; }
    if (v >= 前準) { 前後 = "前"; return 交中度 - v; }
    前後 = "—"; return v;
}
inline 分数 食分(分数 去交, bool 陰, bool 月食) {
    分数 限 = 月食 ? 月食限 : (陰 ? 日食陰歷限 : 日食陽歷限);
    分数 法 = 月食 ? 月食定法 : (陰 ? 日食陰歷定法 : 日食陽歷定法);
    if (去交 >= 限) return 0.0;
    return (限 - 去交) * 100.0 / 法;
}
inline 分数 定用分(分数 食分值, 分数 行度, bool 月食) {
    分数 上 = 月食 ? 30.0 : 20.0, 因 = 月食 ? 4920.0 : 5740.0;

    分数 v = 食分值 * (上 - 食分值);
    if (v <= 0) return 0.0;
    return std::sqrt(v) * 因 / 入定限行度(行度);
}
inline 五限 月食五限(分数 食分值, 分数 行度, 分数 甚分) {
    分数 用 = 定用分(食分值, 行度, true);
    if (食分值 <= 10.0)
        return {甚分 - 用, 0, 甚分, 0, 甚分 + 用, 用, 0, 0, false};
    分数 既内值 = 食分值 - 10.0;
    分数 v = 既内值 * (10.0 - 既内值);
    分数 内分 = (v > 0) ? std::sqrt(v) * 4920.0 / 入定限行度(行度) : 0.0;
    分数 外分 = 用 - 内分, 初虧 = 甚分 - 用;
    return {初虧, 初虧 + 外分, 甚分, 甚分 + 内分, 甚分 + 内分 + 外分, 用, 内分, 外分, true};
}

inline std::vector<std::tuple<分数, int, int>>
月食入更點(分数 晨分, const std::vector<分数>& 諸分) {
    分数 更法 = 晨分 * 2 / 5, 點法 = 更法 / 5, 昏分 = 日周 - 晨分;
    std::vector<std::tuple<分数, int, int>> 出;
    for (分数 v : 諸分) {
        分数 x;
        if (v >= 昏分) x = v - 昏分;
        else if (v <= 晨分) x = v + 晨分;
        else { 出.emplace_back(v, -1, -1); continue; }
        int 更 = static_cast<int>(x / 更法);
        int 點 = static_cast<int>((x - 更 * 更法) / 點法 + 0.5);
        出.emplace_back(v, 更, 點);
    }
    return 出;
}
inline const char* 食所起(分数 食分值, bool 陰, bool 月食) {
    if (!月食) {
        if (食分值 >= 8) return "初起正西，復於正東";
        return 陰 ? "初起西北，甚於正北，復於東北" : "初起西南，甚於正南，復於東南";
    }
    if (食分值 >= 8) return "初起正東，復於正西";
    return 陰 ? "初起東南，甚於正南，復於西南" : "初起東北，甚於正北，復於西北";
}
inline 分数 帶食所見(分数 食甚分, 分数 日出入分, 分数 初虧, 分数 復圓,
                    分数 所食分, 分数 用分) {
    if (!(初虧 <= 日出入分 && 日出入分 <= 復圓) || 用分 <= 0) return -1;
    分数 差 = std::fabs(食甚分 - 日出入分);
    分数 v = 所食分 - 差 * 所食分 / 用分;
    return v > 0 ? v : 0;
}

inline 分数 食甚宿次(分数 食甚入盈縮歷定度, bool 盈否, int 年, bool 望,
                     std::string& 宿, 分数& 度, 勘 k = 原文) {
    分数 定積 = 食甚入盈縮歷定度 + (盈否 ? 0.0 : 半歲周日);
    if (望) 定積 += 半周天;
    std::string 冬宿;
    分数 黃 = 冬至加時黃道日度(年, 冬宿, k);
    分数 v = std::fmod(黃道積度於(冬宿, 黃) + 定積, 周天度);
    if (v < 0) v += 周天度;
    auto r = 命宿於(v, 黃道宿度());
    宿 = r.first; 度 = r.second;
    return 定積;
}

inline std::vector<段位> 諸段(const std::string& 星, int 年, 分数& 末日, 分数& 末度,
                              勘 k = 原文) {
    auto r = 平合定積(星, 年, k);
    分数 积日 = r.定積, 积度 = 0.0;
    std::vector<段位> 出;
    for (auto& g : 段目(星)) {
        出.push_back({g.名, 积日, 积度, g.初行率, g.限度});
        积日 += g.段日; 积度 += g.平度;
    }
    末日 = 积日; 末度 = 积度;
    return 出;
}

inline std::tuple<std::vector<std::tuple<std::string, 分数, 分数, 分数, 分数>>, 分数, 分数>
諸段(const std::string& 星, int 年, 勘 k = 原文) {
    auto q = 平合定積(星, 年, k);
    分数 积日 = q.定積, 积度 = 0;
    std::vector<std::tuple<std::string, 分数, 分数, 分数, 分数>> 出;
    for (auto& g : 段目(星)) {
        出.emplace_back(g.名, 积日, 积度, g.初行率, g.限度);
        积日 += g.段日; 积度 += g.平度;
    }
    return {出, 积日, 积度};
}
inline 分数 平合(const std::string& 星, int 年, 分数& 後合分, 勘 k = 原文) {
    const 星率& p = 率(星);
    分数 积 = 中積(年, k);
    if (年 <= 曆元) {
        後合分 = std::fmod(积 - p.合應, p.周率);
        if (後合分 < 0) 後合分 += p.周率;
    } else {
        分数 前合 = std::fmod(积 + p.合應, p.周率);
        if (前合 < 0) 前合 += p.周率;
        後合分 = p.周率 - 前合;
    }
    return 後合分 / 日周;
}
inline 分数 入歷(const std::string& 星, int 年, 分数 後合分, 勘 k = 原文) {
    const 星率& p = 率(星);
    分数 积 = 中積(年, k), v;
    if (年 <= 曆元) {
        v = std::fmod(积 - p.歷應, p.歷率); if (v < 0) v += p.歷率;
        v = std::fmod(p.歷率 - v, p.歷率) + 後合分;
    } else {
        v = std::fmod(积 + p.歷應 + 後合分, p.歷率);
    }
    v = std::fmod(v, p.歷率); if (v < 0) v += p.歷率;
    return v / p.度率;
}

inline 分数 五星盈縮差(const std::string& 星, 分数 入歷度, bool& 盈否) {
    const 星率& p = 率(星);
    分数 v = std::fmod(入歷度, 歷度); if (v < 0) v += 歷度;
    盈否 = (v < 歷中);
    分数 h = 盈否 ? v : (v - 歷中);
    分数 限 = (星 == "火") ? (盈否 ? 火盈初限 : 火縮初限) : 象限;

    分数 L = (h <= 限) ? h : (歷中 - h);
    bool 盈组 = (星 == "火") ? (盈否 == (h <= 限)) : 盈否;
    分数 立 = 盈组 ? p.盈立差 : p.縮立差;
    分数 平 = 盈组 ? p.盈平差 : p.縮平差;
    分数 定 = 盈组 ? p.盈定差 : p.縮定差;
    return (定 + (立 * L + 平) * L) * L / 1e8;
}

inline 分数 五星盈縮差_又術(const std::string& 星, 分数 入歷度, bool& 盈否) {
    auto& p = 率(星);
    分数 v = std::fmod(入歷度, 歷度);
    if (v < 0) v += 歷度;
    盈否 = (v < 歷中);
    分数 h = 盈否 ? v : v - 歷中;
    分数 限 = (星 == "火") ? (盈否 ? 火盈初限 : 火縮初限) : 象限;
    分数 L = (h <= 限) ? h : (歷中 - h);
    bool 盈组 = (星 == "火") ? (盈否 == (h <= 限)) : 盈否;
    三次差 三 = 盈组 ? 三次差{p.盈立差, p.盈平差, p.盈定差}
                     : 三次差{p.縮立差, p.縮平差, p.縮定差};
    int n = static_cast<int>(L / 歷策);
    auto t = 立成(三, n + 2, 歷策, 1.0);
    return (std::get<2>(t[n]) + std::get<1>(t[n]) * (L - n * 歷策) / 歷策) / 1e8;
}
inline 平合定 平合定積(const std::string& 星, int 年, 勘 k) {
    分数 後合分; 分数 中積日 = 平合(星, 年, 後合分, k);
    分数 歷 = 入歷(星, 年, 後合分, k);
    bool 盈否; 分数 差 = 五星盈縮差(星, 歷, 盈否);
    分数 定積 = 中積日 + (盈否 ? 差 : -差);
    int 日0; 分数 分0; 天正冬至(年, 日0, 分0, k);
    分数 总 = static_cast<分数>(日0) * 日周 + 分0 + 定積 * 日周;
    return {中積日, 歷, 差, 盈否, 定積, std::fmod(总, 日周),
            干支(static_cast<long long>(总 / 日周))};
}

inline std::vector<std::tuple<std::string, int, 分数>>
平合諸段所在月日(const std::string& 星, int 年, 勘 k = 原文) {
    int 日0; 分数 分0, 閏餘; 分数 积;
    天正經朔(年, 日0, 分0, 閏餘, 积, k);
    分数 閏日 = 閏餘 / 日周, 朔策 = 朔實 / 日周;
    auto q = 平合定積(星, 年, k);
    分数 积日 = q.定積;
    std::vector<std::tuple<std::string, int, 分数>> 出;
    for (auto& g : 段目(星)) {
        分数 v = 积日 + 閏日;
        int 月數 = static_cast<int>(std::floor(v / 朔策));
        出.emplace_back(g.名, 月數, v - 月數 * 朔策);
        积日 += g.段日;
    }
    return 出;
}

inline std::vector<std::tuple<std::string, 分数, std::string, 分数>>
平合諸段加時定星(const std::string& 星, int 年, 勘 k = 原文) {
    分数 後合分; 平合(星, 年, 後合分, k);
    分数 入歷0 = 入歷(星, 年, 後合分, k);
    std::string 冬宿;
    分数 黃 = 冬至加時黃道日度(年, 冬宿, k);
    分数 基 = 黃道積度於(冬宿, 黃), 中星 = 0, 累限 = 0;
    分数 倍 = (星 == "金") ? 2.0 : ((星 == "水") ? 3.0 : 1.0);
    std::vector<std::tuple<std::string, 分数, std::string, 分数>> 出;
    for (auto& g : 段目(星)) {
        bool 盈否;
        分数 x = std::fmod(入歷0 + 累限, 歷度); if (x < 0) x += 歷度;
        分数 差 = 五星盈縮差(星, x, 盈否);
        分数 定星 = 中星 + (盈否 ? 差 : -差) * 倍;
        分数 v = std::fmod(基 + 定星, 周天度); if (v < 0) v += 周天度;
        auto r = 命宿於(v, 黃道宿度());
        出.emplace_back(g.名, 定星, r.first, r.second);
        中星 += g.平度; 累限 += g.限度;
    }
    return 出;
}

inline 分数 諸段初日夜半定星(分数 初行率, 分数 加時分, 分数 加時定星, bool 退 = false) {
    分数 v = 初行率 * 加時分 / 日周;
    return 退 ? 加時定星 + v : 加時定星 - v;
}
inline std::vector<分数> 諸段平行分(const std::string& 星) {
    std::vector<分数> 出;
    for (auto& g : 段目(星)) 出.push_back(g.段日 ? g.平度 / g.段日 : 0.0);
    return 出;
}
inline std::vector<段差> 諸段增減差(const std::string& 星) {
    const auto& 表 = 段目(星);
    auto 平 = 諸段平行分(星);
    size_t n = 表.size();
    std::vector<分数> 增(n, 0), 初(n, 0), 末(n, 0), 差(n, 0);
    std::vector<bool> 有(n, false);
    auto 日差於 = [&](size_t i, 分数 g) {
        return (表[i].段日 > 1) ? (g * 2) / (表[i].段日 - 1) : 0.0; };
    auto 無汎差 = [&](const std::string& 名) {
        return 名.find("伏") != std::string::npos || 名.find("退") != std::string::npos
            || 前遲(星, 名) || 後遲(星, 名); };

    for (size_t i = 0; i < n; ++i) {
        std::string 名 = 表[i].名;
        if (無汎差(名)) continue;
        分数 前 = (i > 0) ? 平[i-1] : 平[i], 後 = (i+1 < n) ? 平[i+1] : 平[i];
        分数 g = std::fabs(前 - 後) * 2 / 10;

        bool 前多後少 = (i > 0 && i+1 < n && 平[i-1] > 平[i+1]);
        增[i] = g; 有[i] = true;
        初[i] = 前多後少 ? 平[i] + g : 平[i] - g;
        末[i] = 前多後少 ? 平[i] - g : 平[i] + g;

        差[i] = 日差於(i, g);
    }
    for (size_t i = 0; i < n; ++i) {
        std::string 名 = 表[i].名;
        if (名.find("退") == std::string::npos) continue;
        分数 p = 平[i], g;
        if (星 == "木" || 星 == "火" || 星 == "土") g = std::fabs(p * 6 / 10);
        else if (星 == "金")                        g = std::fabs(p * 3 / 10 / 2);
        else                                        g = std::fabs(p / 2);
        bool 晨 = (名.rfind("晨", 0) == 0);
        分数 a = std::fabs(p), 初絕;
        if (星 == "木" || 星 == "火" || 星 == "土") 初絕 = 晨 ? a - g : a + g;
        else                                        初絕 = 晨 ? a + g : a - g;
        分数 号 = (p < 0) ? -1.0 : 1.0;
        增[i] = g; 有[i] = true;
        初[i] = 号 * 初絕; 末[i] = 号 * (2 * a - 初絕);
        差[i] = 日差於(i, g);
    }
    for (size_t i = 0; i < n; ++i) {
        std::string 名 = 表[i].名;
        if (名.find("退") != std::string::npos) continue;
        分数 p = 平[i]; int 邻 = 0;
        if (名 == "合伏" && i+1 < n && 有[i+1]) { 末[i] = 初[i+1] + 差[i+1]/2; 邻 = 1; }
        else if (名.find("伏") != std::string::npos && i > 0 && 有[i-1]) {
            初[i] = 末[i-1] + 差[i-1]/2; 邻 = 2; }
        else if (前遲(星, 名) && i > 0 && 有[i-1]) { 初[i] = 末[i-1] - 2*差[i-1]; 邻 = 2; }
        else if (後遲(星, 名) && i+1 < n && 有[i+1]) { 末[i] = 初[i+1] - 2*差[i+1]; 邻 = 1; }
        if (!邻) continue;
        分数 有值 = (名 == "合伏" || 邻 == 1) ? 末[i] : 初[i];
        分数 g = std::fabs(有值 - p);
        增[i] = g; 有[i] = true;
        if (名 == "合伏")      初[i] = (末[i] < p) ? p + g : p - g;
        else if (邻 == 2)     末[i] = (初[i] < p) ? p + g : p - g;
        else                  初[i] = (末[i] < p) ? p + g : p - g;
        差[i] = 日差於(i, g);
    }
    std::vector<段差> 出;
    for (size_t i = 0; i < n; ++i)
        出.push_back({表[i].名, 平[i], 增[i],
                      有[i] ? 初[i] : 平[i], 有[i] ? 末[i] : 平[i], 差[i]});
    return 出;
}

inline std::vector<分数> 每日星行(const std::string& 星, size_t 段序, int n = -1) {
    auto g = 諸段增減差(星);
    if (段序 >= g.size()) return {};
    int N = (n < 0) ? static_cast<int>(段目(星)[段序].段日) : n;
    分数 向 = (g[段序].初日行 > g[段序].末日行) ? -1.0 : 1.0;
    std::vector<分数> 出;
    for (int k = 0; k < (N > 0 ? N : 0); ++k)
        出.push_back(g[段序].初日行 + 向 * g[段序].日差 * k);
    return 出;
}

inline std::vector<std::tuple<int, std::string, 分数>>
每日星行宿次(const std::string& 星, int 段序, 分数 初日夜半定星, int 上限) {
    auto 行 = 每日星行(星, 段序, 上限);
    分数 度 = 初日夜半定星;
    std::vector<std::tuple<int, std::string, 分数>> 出;
    for (size_t i = 0; i < 行.size(); ++i) {
        分数 v = std::fmod(度, 周天度); if (v < 0) v += 周天度;
        auto r = 命宿於(v, 黃道宿度());
        出.emplace_back(static_cast<int>(i), r.first, r.second);
        度 += 行[i];
    }
    return 出;
}
inline 分数 見伏入盈縮歷(分数 定積日, bool& 盈) {
    分数 d = std::fmod(定積日, static_cast<分数>(歲實) / 日周);
    if (d < 0) d += static_cast<分数>(歲實) / 日周;
    盈 = (d <= 半歲周日);
    分数 v = 盈 ? d : (d - 半歲周日);
    return (v <= 象限) ? v : (半歲周日 - v);
}

inline 分数 見伏行差(const std::string& 星, 分数 段初日星行分, 分数 段初日太陽行分,
                     bool 退合 = false, bool 水夕伏晨見 = false) {
    if (水夕伏晨見) return 段初日太陽行分;
    if (退合 && (星 == "金" || 星 == "水")) return 段初日星行分 + 段初日太陽行分;
    return std::fabs(段初日星行分 - 段初日太陽行分);
}
inline 分数 定合見伏汎積(const std::string& 星, 分数 定積日, 分数 盈縮差值,
                         bool 盈否, 分数 行差, bool 退合 = false) {
    if (星 == "木" || 星 == "火" || 星 == "土") return 定積日;
    分数 差 = 盈縮差值 * ((星 == "水") ? 2 : 1);
    分数 日 = 行差 ? 差 / 行差 : 0.0;
    if (退合) return 定積日 + (盈否 ? 日 : -日);
    return 定積日 - (盈否 ? 日 : -日);
}
inline 定合 定合定積定星(const std::string& 星, int 年, bool 退合 = false, 勘 k = 原文) {
    auto r = 平合定積(星, 年, k);
    auto 段 = 諸段增減差(星);
    分数 星行分 = 段.empty() ? 0.0 : 段[0].初日行;
    bool 太陽盈; 分数 太陽積 = 太陽盈縮積(r.定積, 太陽盈);
    分数 日行 = 太陽行度(r.定積 * 日周);
    分数 行差 = 見伏行差(星, 星行分, 日行, 退合);
    分数 汎積 = 定合見伏汎積(星, r.定積, r.盈縮, r.盈否, 行差, 退合);
    分数 距合差日 = 行差 ? 太陽積 / 行差 : 0.0;
    分数 距合差度 = 太陽積 - 距合差日 * 日行;
    分数 定積, 定星;
    bool 外三 = (星 == "木" || 星 == "火" || 星 == "土");
    if (外三) { 定積 = 太陽盈 ? 汎積 - 距合差日 : 汎積 + 距合差日; }
    else               { 定積 = 太陽盈 ? 汎積 + 距合差日 : 汎積 - 距合差日; }
    定星 = 太陽盈 ? 距合差度 : -距合差度;
    int 日0; 分数 分0; 天正冬至(年, 日0, 分0, k);
    分数 总 = static_cast<分数>(日0) * 日周 + 分0 + 定積 * 日周;
    return {汎積, 行差, 太陽積, 太陽盈, 距合差日, 距合差度, 定積, 定星,
            std::fmod(总, 日周), 干支(static_cast<long long>(总 / 日周))};
}

inline bool 徑求合伏定日(const std::string& 星, 分数 夜半黃道日度, 分数 星夜半黃道宿次,
                         分数 太陽行分, 分数 星行分, bool 退合 = false,
                         分数 次日日度 = 0, 分数 次日星宿次 = 0) {
    auto 正 = [](分数 v) { v = std::fmod(v, 周天度); return v < 0 ? v + 周天度 : v; };
    if (星 == "木" || 星 == "火" || 星 == "土")
        return 正(星夜半黃道宿次 - 夜半黃道日度) <= 太陽行分;
    if (!退合)
        return 正(夜半黃道日度 - 星夜半黃道宿次) <= std::fabs(星行分);
    分数 今 = 正(星夜半黃道宿次 - 夜半黃道日度), 次 = 正(次日星宿次 - 次日日度);
    return 今 > 0 && 今 < 象限 && 次 > 周天度 - 象限;
}

inline 分数 木火土定見伏(const std::string& 星, 分数 汎積, bool 見, bool 晨, 分数 行差) {
    分数 歲周 = static_cast<分数>(歲實) / 日周;
    分数 v = std::fmod(晨 ? 汎積 + 91.31106 : 汎積 - 91.31106, 歲周);
    if (v < 0) v += 歲周;
    分数 w = (v <= 半歲周日) ? v * v : (歲周 - v) * (歲周 - v);
    分数 度 = w / 75.0 / 100.0;
    分数 日 = 行差 ? 度 * 率(星).伏見 / 15.0 / 行差 : 0.0;
    return 見 ? 汎積 + 日 : 汎積 - 日;
}

inline 分数 金水定見伏(const std::string& 星, 分数 汎積, bool 見, bool 晨,
                       分数 行差, 分数 太陽積, bool 太陽盈) {
    分数 日 = 行差 ? 太陽積 / 行差 : 0.0;
    分数 常積;
    bool 夕見晨伏 = (!晨 && 見) || (晨 && !見);
    if (夕見晨伏) 常積 = 太陽盈 ? 汎積 + 日 : 汎積 - 日;
    else          常積 = 太陽盈 ? 汎積 - 日 : 汎積 + 日;
    分数 歲周 = static_cast<分数>(歲實) / 日周;
    常積 = std::fmod(常積, 歲周); if (常積 < 0) 常積 += 歲周;
    bool 冬至後 = (常積 <= 半歲周日);
    分数 v = 冬至後 ? 常積 : 常積 - 半歲周日;
    分数 w = (v <= 91.31106) ? v * v : (半歲周日 - v) * (半歲周日 - v);
    bool 晨見夕伏 = (晨 && 見) || (!晨 && !見);
    分数 法 = ((冬至後 && 晨見夕伏) || (!冬至後 && !晨見夕伏)) ? 18.0 : 75.0;
    分数 度 = w / 法 / 100.0;
    分数 d = 行差 ? 度 * 率(星).伏見 / 15.0 / 行差 : 0.0;
    if (晨見夕伏) return 冬至後 ? 常積 + d : 常積 - d;
    return 冬至後 ? 常積 - d : 常積 + d;
}

}
