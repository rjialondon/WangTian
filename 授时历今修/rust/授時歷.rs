#![allow(non_snake_case, non_upper_case_globals)]




pub const 日周: i64 = 10000;
pub const 紀法: i64 = 60;
pub const 曆元: i32 = 1281;

pub const 歲實: f64 = 3652428.5017; // 原文 3652425（i64）→ 今修 3652428.5017（f64；NASA 冬至 1–2030 定）
pub const 氣應: f64 = 550729.8; // 原文 550600（i64）→ 今修 550729.8（f64；NASA 冬至定）
pub const 閏應: f64 = 202084.8; // 原文 201850（i64）→ 今修 202084.8（f64；NASA 朔定，随氣應同移）
pub const 旬周: i64 = 600000;
pub const 歲差: f64 = 162.5; // 原文 150 → 今修 162.5，周天与歲實同向消長（SIMBAD 箕距星 1280–2025 定）
pub const 周天分: f64 = 歲實 + 歲差; // 原文 3652575（i64）→ 今修 由歲實·歲差算（f64）

pub const 朔實: f64 = 295305.89; // 原文 295305.93 → 今修（NASA 朔 1205–1395 定）
pub const 氣策: f64 = 歲實 / 24.0; // 原文 152184.375 → 今修 由歲實算
pub const 弦策: f64 = 朔實 / 4.0; // 原文 73826.4825 → 今修 由朔實算
pub const 土王策: f64 = 歲實 / 120.0; // 原文 30436.875 → 今修 由歲實算

pub const 周天度: f64 = 365.2575;
pub const 半歲周: f64 = 歲實 / 2.0; // 原文 1826212.5 → 今修 由歲實算
pub const 半周天: f64 = 182.628750;
pub const 半歲周日: f64 = 歲實 / (2.0 * 日周 as f64); // 原文 182.62125 → 今修 由歲實算
pub const 象限: f64 = 91.314375;
pub const 盈初縮末限: f64 = 889092.25;
pub const 縮初盈末限: f64 = 半歲周 - 盈初縮末限; // 原文 937120.25 → 今修 由半歲周算

pub const 辰法: f64 = 10000.0;
pub const 半辰法: f64 = 5000.0;
pub const 刻法: f64 = 1200.0;

#[derive(Clone, Copy)]
pub struct 三次差 { pub 立差: f64, pub 平差: f64, pub 定差: f64 }
pub const 盈: 三次差 = 三次差 { 立差: 27.187, 平差: 21574.2, 定差: 4501816.4 }; // 原文 31, 24600, 5133200 → 今修 ×0.877（NASA 朔 1205–1395 定）
pub const 縮: 三次差 = 三次差 { 立差: 23.679, 平差: 19381.7, 定差: 4271516.2 }; // 原文 27, 22100, 4870600 → 今修 ×0.877
pub const 遲疾: 三次差 = 三次差 { 立差: 296.4, 平差: 25627.2, 定差: 10132320.0 }; // 原文 325, 28100, 11110000 → 今修 ×0.912（NASA 朔定）

pub const 轉終分: f64 = 275545.58; // 原文 275546 → 今修（NASA 朔 1205–1395 定）
pub const 轉中: f64 = 轉終分 / 2.0; // 原文 137773 → 今修 由轉終分算
pub const 轉應: f64 = 130410.8; // 原文 131904 → 今修（NASA 朔定，随氣應同移）
pub const 轉差: f64 = 19759.93;
pub const 月平行: f64 = 13.368750;
pub const 初限: f64 = 84.0;
pub const 中限: f64 = 168.0;
pub const 周限: f64 = 336.0;

pub const 限數: f64 = 12.20;
pub const 限分: f64 = 10000.0 / 12.20;
pub const 太陽每限行: f64 = 1.0 / 12.20;

pub const 轉定度: [f64; 28] = [
    14.6764, 14.5573, 14.4290, 14.2130, 13.9877, 13.7271, 13.4446,
    13.2353, 12.9475, 12.6948, 12.4777, 12.2960, 12.0466, 12.0462,
    12.0858, 12.2122, 12.3752, 12.5730, 12.8620, 13.0753, 13.3377,
    13.5712, 13.8511, 14.0955, 14.3460, 14.4782, 14.6163, 14.7154,
];

#[derive(Clone, Copy)]
#[allow(dead_code)]
pub struct 勘 { pub 名: &'static str, pub 周天分: i64, pub 消長每: i64, pub 消長每下: i64 }
pub const 原文:   勘 = 勘 { 名: "原文",   周天分: 3652575, 消長每: 100,  消長每下: 100  };
pub const 新勘:   勘 = 勘 { 名: "新勘",   周天分: 3652566, 消長每: 1000, 消長每下: 1000 };
pub const 無消長: 勘 = 勘 { 名: "無消長", 周天分: 3652575, 消長每: 0,    消長每下: 0    };
pub const 分向:   勘 = 勘 { 名: "分向",   周天分: 3652575, 消長每: 100,  消長每下: 1000 };

const 干: [&str; 10] = ["甲","乙","丙","丁","戊","己","庚","辛","壬","癸"];
const 支: [&str; 12] = ["子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥"];

pub struct 朔位 {
    pub 經: f64, pub 定: f64,
    pub 盈縮: f64, pub 盈否: bool,
    pub 遲疾: f64, pub 疾否: bool,
    pub 行度: f64, pub 改正: f64,
}

use crate::數表::*;

#[allow(dead_code)]
pub const 北極出地: f64 = 40.95;
pub const 冬至去極: f64 = 115.2173;
pub const 夏至去極: f64 = 67.4113;
pub const 冬至晝: f64 = 3815.92;
pub const 夏至晝: f64 = 6184.08;
pub const 昏明: f64 = 250.0;
pub const 恒星日度: f64 = 366.2575;
pub const 半恒星日度: f64 = 183.128750;
pub const 半日周: f64 = 5000.0;

pub const 交終分: f64 = 272122.24;
pub const 交中分: f64 = 136061.12;
pub const 交差: f64 = 朔實 - 交終分; // 原文 23183.69 → 今修 由朔實算
pub const 交望: f64 = 朔實 / 2.0; // 原文 147652.965 → 今修 由朔實算
pub const 交應: f64 = 260422.66; // 原文 260187.86 → 今修 随閏應同移
pub const 交終度: f64 = 363.7934;
pub const 交中度: f64 = 181.8967;
pub const 正交: f64 = 357.64;
pub const 中交: f64 = 188.05;
pub const 日食陽歷限: f64 = 6.0;
pub const 日食陽歷定法: f64 = 60.0;
pub const 日食陰歷限: f64 = 8.0;
pub const 日食陰歷定法: f64 = 80.0;
pub const 月食限: f64 = 13.05;
pub const 月食定法: f64 = 87.0;
pub const 後準: f64 = 15.5;
pub const 前準: f64 = 166.3968;
pub const 交終日: f64 = 27.212224;
#[derive(Default, Clone, Copy)]
#[allow(dead_code)]
pub struct 五限位 {
    pub 初虧: f64, pub 食既: f64, pub 食甚: f64, pub 生光: f64, pub 復圓: f64,
    pub 定用: f64, pub 既内: f64, pub 既外: f64, pub 既: bool,
}
#[derive(Default, Clone)]
pub struct 交位 {
    pub 月: usize, pub 望: bool, pub 日: i64, pub 定分: f64, pub 甚分: f64,
    pub 交定: f64, pub 行度: f64, pub 定度: f64, pub 去交: f64,
    pub 陰: bool, pub 前: bool, pub 食分: f64, pub 定用: f64,
    pub 初虧: f64, pub 復圓: f64, pub 既: bool, pub 所起: &'static str,
}
#[allow(dead_code)]
pub struct 平合位 {
    pub 中積: f64, pub 入歷: f64, pub 盈縮: f64, pub 盈否: bool,
    pub 定積: f64, pub 日辰: String, pub 分: f64,
}
pub struct 段差位 {
    pub 名: &'static str, pub 平行分: f64, pub 增減差: f64,
    pub 初日行: f64, pub 末日行: f64, pub 日差: f64,
}
#[allow(dead_code)]
pub struct 定合位 {
    pub 太陽積: f64, pub 太陽盈: bool, pub 行差: f64, pub 汎積: f64,
    pub 距合差日: f64, pub 距合差度: f64, pub 定積: f64, pub 定星: f64,
    pub 日辰: String, pub 分: f64,
}

pub const 月閏_載: f64 = 9063.82;

pub struct 用事位 { pub 名: &'static str, pub 行: &'static str, pub 日: i64, pub 分: f64 }
pub struct 候位 { pub 氣: &'static str, pub 序: usize, pub 候: &'static str,
                  pub 日: i64, pub 分: f64 }


pub const 沒限: f64 = (16 * 日周) as f64 - 氣策; // 原文 7815.625 → 今修 由氣策算
pub const 氣盈: f64 = 氣策 - (15 * 日周) as f64; // 原文 2184.375 → 今修 由氣策算
pub const 朔虚: f64 = (30 * 日周) as f64 - 朔實; // 原文 4694.07 → 今修 由朔實算
pub const 周應: f64 = 3153327.1; // 原文 3151075（i64）→ 今修 3153327.1（f64；SIMBAD 箕距星定）
pub const 半象: f64 = 象限 / 2.0;

pub struct 閏位 { pub 月: usize, pub 無中氣: bool, pub 定朔: f64, pub 含中氣: usize }



pub fn 消長每於(年: i32, k: 勘) -> i64 { if 年 > 曆元 { k.消長每下 } else { k.消長每 } }



pub fn 距算(年: i32) -> i64 {
    (年 - 曆元).unsigned_abs() as i64
}

pub const 百年消長: f64 = 0.0832; // 原文 每百年一分 → 今修 每百年 0.0832 分（NASA 冬至 1–2030 定）

pub fn 中積(年: i32, _k: 勘) -> f64 {
    let n = 距算(年);
    let v = 百年消長 * (n / 100) as f64; // 原文 v＝⌊n/每⌋ 分（i64，依勘）→ 今修 v＝0.0832·⌊n/100⌋ 分；勘不再分
    n as f64 * (if 年 < 曆元 { 歲實 + v } else { 歲實 - v })
}

pub fn 干支(n: i64) -> String {
    let n = n.rem_euclid(60);
    format!("{}{}", 干[(n % 10) as usize], 支[(n % 12) as usize])
}

pub fn 定限行度(轉定度值: f64, 以分: bool) -> f64 {
    let v = (轉定度值 - 1.0) / 限數;
    if 以分 { v * 100.0 } else { v }
}
pub fn 遲疾限下行度(轉定度值: f64) -> f64 { 定限行度(轉定度值, false) }
pub fn 入定限行度(轉定度值: f64) -> f64   { 定限行度(轉定度值, true) }

fn 插(表: &[f64], x: f64) -> f64 {
    if x <= 0.0 { return 表[0]; }
    let i = x as usize;
    if i >= 表.len() - 1 { return 表[表.len() - 1]; }
    表[i] + (x - i as f64) * (表[i + 1] - 表[i])
}
fn 反插(表: &[f64], y: f64) -> f64 {
    let (mut i, mut lo, mut hi) = (0usize, 0i64, 表.len() as i64 - 1);
    while lo <= hi {
        let mid = (lo + hi) / 2;
        if 表[mid as usize] <= y { i = mid as usize; lo = mid + 1; } else { hi = mid - 1; }
    }
    if i > 表.len() - 2 { i = 表.len() - 2; }
    let d = 表[i + 1] - 表[i];
    i as f64 + if d != 0.0 { (y - 表[i]) / d } else { 0.0 }
}
pub fn 赤道積度轉黃道(A: f64) -> f64 {
    let A = A.rem_euclid(周天度);
    let q = (A / 象限) as i64;
    let r = A - q as f64 * 象限;
    let l = if q % 2 == 0 { 反插(&赤道積度, r) } else { 插(&赤道積度, r) };
    (q as f64 * 象限 + l).rem_euclid(周天度)
}
pub fn 宿周天() -> f64 { 黃道宿度.iter().map(|s| s.度).sum() }
#[allow(dead_code)]
pub fn 命宿(积: f64) -> String {
    let 周 = 宿周天();
    let 积 = 积.rem_euclid(周);
    let mut s = 0.0;
    for x in 黃道宿度.iter() {
        if 积 < s + x.度 { return format!("{}{:.2}度", x.名, 积 - s); }
        s += x.度;
    }
    format!("{:.2}度", 积)
}

pub fn 入限(黃道積度: f64) -> (f64, bool) {
    let L = 黃道積度.rem_euclid(周天度);
    let d = L.rem_euclid(半歲周日);
    let 外 = !(象限 < L && L < 周天度 - 象限);
    (if d <= 象限 { d } else { 半歲周日 - d }, 外)
}
pub fn 半晝分(入盈縮歷定度: f64, 盈否: bool) -> f64 {
    半晝夜分(if 盈否 { 入盈縮歷定度 } else { 半歲周日 + 入盈縮歷定度 })
}
pub fn 差之加減(盈否: bool, 定度: f64, 陰: bool, 前: bool, 南北: bool, 中前: bool) -> i32 {
    let 甲 = if 南北 {
        (盈否 && 定度 <= 象限) || (!盈否 && 定度 > 象限)
    } else {
        (盈否 && 中前) || (!盈否 && !中前)
    };
    if 甲 { if 前 { if 陰 { -1 } else { 1 } } else if 陰 { 1 } else { -1 } }
    else  { if 前 { if 陰 { 1 } else { -1 } } else if 陰 { -1 } else { 1 } }
}
pub fn 交食(年: i32, k: 勘, n: usize) -> Vec<交位> {
    let 朔 = 定朔(年, k, n);
    let (_, _, 閏餘, 积) = 天正經朔(年, k);
    let 交歷0 = 入交(积, 閏餘, 年);
    let 盈歷0 = 入盈縮(閏餘);
    let 轉歷0 = 入轉(积, 閏餘, 年);
    let mut 出 = Vec::with_capacity(n * 2);
    for i in 0..n {
        for w in 0..2 {
            let 望 = w == 1;
            let 步 = if 望 { 交望 } else { 0.0 };
            let 弦步 = if 望 { 弦策 * 2.0 } else { 0.0 };
            let 交汎 = (交歷0 + i as f64 * 朔實 + 步).rem_euclid(交終分);
            let 經总 = 朔[i].經 + 弦步;
            let 盈歷 = 盈歷0 + i as f64 * 朔實 + 弦步;
            let 轉歷 = (轉歷0 + i as f64 * 朔實 + 弦步).rem_euclid(轉終分);
            let (s, 盈否) = 盈縮差(盈歷);
            let (cc, 疾否, 行度) = 遲疾差(轉歷);
            let 改正 = ((if 盈否 { s } else { -s }) + (if 疾否 { -cc } else { cc }))
                       * 限分 / 遲疾限下行度(行度);
            let 定总 = 經总 + 改正;
            let 定日 = ((定总 / 日周 as f64) as i64) % 紀法;
            let 定分 = 定总.rem_euclid(日周 as f64);
            let 交加時 = (交汎 + 改正).rem_euclid(交終分);
            let (甚分, 距午, 位) = 食甚定分(定分, 望);
            let 歷 = (盈歷 + 改正 + (甚分 - 定分)).rem_euclid(2.0 * 半歲周);
            let (s2, 盈否2) = 盈縮差(歷);
            let 定度 = ((歷 / 日周 as f64).rem_euclid(半歲周日)
                        + if 盈否2 { s2 } else { -s2 }).rem_euclid(半歲周日);
            let 交定 = 交定度(交加時, s2, 盈否2);
            let mut r = 交位 { 月: i + 1, 望, 日: 定日, 定分, 甚分,
                               交定, 行度, 定度, 所起: "", ..Default::default() };
            if 望 {
                let (去, 陰, 前後) = 月食去交(交定);
                r.去交 = 去; r.陰 = 陰; r.前 = 前後 == "前";
                r.食分 = if 前後 != "—" { 食分(去, 陰, true) } else { 0.0 };
                if r.食分 > 0.0 {
                    let f = 月食五限(r.食分, 行度, 甚分);
                    r.初虧 = f.初虧; r.復圓 = f.復圓; r.定用 = f.定用; r.既 = f.既;
                    r.所起 = 食所起(r.食分, 陰, true);
                }
            } else {
                let 半晝v = 半晝分(定度, 盈否2);
                let (nb, nb号) = 南北差(定度, 距午, 半晝v);
                let (ew, ew号) = 東西差(定度, 距午);
                let (_, 陰0, 前0) = 日食去交(交定, 正交, 中交);
                let 中前 = 位 == "中前";
                let 南北号 = 差之加減(盈否2, 定度, 陰0, 前0, true, 中前)  * nb号;
                let 東西号 = 差之加減(盈否2, 定度, 陰0, 前0, false, 中前) * ew号;
                let 正交限 = 正交 + 南北号 as f64 * nb + 東西号 as f64 * ew;
                let 中交限 = 中交 + 南北号 as f64 * nb + 東西号 as f64 * ew;
                let (去, 陰, 前) = 日食去交(交定, 正交限, 中交限);
                r.去交 = 去; r.陰 = 陰; r.前 = 前;
                r.食分 = 食分(去, 陰, false);
                if r.食分 > 0.0 {
                    let 用 = 定用分(r.食分, 行度, false);
                    r.定用 = 用; r.初虧 = 甚分 - 用; r.復圓 = 甚分 + 用;
                    r.所起 = 食所起(r.食分, 陰, false);
                }
            }
            出.push(r);
        }
    }
    出
}
fn 前遲(星: &str, 名: &str) -> bool {
    match 星 {
        "木" | "火" => 名 == "晨遲末",
        "土"        => 名 == "晨遲",
        "金"        => 名 == "夕遲末",
        _           => 名 == "夕遲",
    }
}
fn 後遲(星: &str, 名: &str) -> bool {
    match 星 {
        "木" | "火" => 名 == "夕遲初",
        "土"        => 名 == "夕遲",
        "金"        => 名 == "晨遲初",
        _           => 名 == "晨遲",
    }
}
pub fn 太陽盈縮積(定積日: f64) -> (f64, bool) { 盈縮差(定積日 * 日周 as f64) }
pub fn 太陽行度(入歷分: f64) -> f64 {
    let h = 100.0;
    let (va, a) = 盈縮差(入歷分 - h);
    let (vb, b) = 盈縮差(入歷分 + h);
    let sa = if a { va } else { -va };
    let sb = if b { vb } else { -vb };
    1.0 + (sb - sa) / (2.0 * h / 日周 as f64)
}
pub fn 月閏() -> f64 {
    (歲實 as f64 - 12.0 * 朔實) / 12.0
}
pub fn 逐候(年: i32, k: 勘) -> Vec<候位> {
    let 候策 = 氣策 / 3.0;
    let (日0, 分0) = 天正冬至(年, k);
    let mut 总 = 日0 as f64 * 日周 as f64 + 分0 as f64;
    let mut 出 = Vec::with_capacity(72);
    for g in 七十二候.iter() {
        for j in 0..3 {
            出.push(候位 { 氣: g.氣, 序: j, 候: g.候[j],
                           日: ((总 / 日周 as f64) as i64) % 紀法,
                           分: 总.rem_euclid(日周 as f64) });
            总 += 候策;
        }
    }
    出
}


pub fn 命宿於(积: f64, 表: &[宿位], 起: Option<(&str, f64)>) -> (&'static str, f64) {
    let 周: f64 = 表.iter().map(|x| x.度).sum();
    let mut 基 = 0.0;
    if let Some((名0, d0)) = 起 {
        let mut t = 0.0;
        for x in 表.iter() {
            if x.名 == 名0 { 基 = t + d0; break; }
            t += x.度;
        }
    }
    let v = (基 + 积).rem_euclid(周);
    let mut t = 0.0;
    for x in 表.iter() {
        if t <= v && v < t + x.度 { return (x.名, v - t); }
        t += x.度;
    }
    (表[0].名, v)
}

pub fn 周天分於(年: i32, _k: 勘) -> f64 {
    let n = 距算(年);
    let v = 百年消長 * (n / 100) as f64;
    if 年 < 曆元 { 周天分 + v } else { 周天分 - v } // 原文 与歲實反向消長（i64，依勘）→ 今修 与歲實同向，歲差恒 162.5
}

pub fn 黃赤道差(年: i32, k: 勘) -> f64 {
    let (_, _, 赤宿度) = 冬至赤道日度(年, k);
    赤宿度 - 赤道積度轉黃道(赤宿度)
}

pub fn 四正定象度(年: i32, k: 勘) -> f64 {
    象限 + (黃赤道差(年, k) - 黃赤道差(年 + 1, k)) / 4.0
}

pub fn 黃道積度於(宿: &str, 度: f64) -> f64 {
    let mut s = 0.0;
    for x in 黃道宿度.iter() {
        if x.名 == 宿 { return s + 度; }
        s += x.度;
    }
    度
}

pub fn 轉定度於(入轉日: f64) -> f64 {
    let i = 入轉日 as i64;
    轉定度[if i < 0 { 0 } else if i > 27 { 27 } else { i as usize }]
}

pub fn 赤道宿度_小計校() -> Vec<(&'static str, f64, f64, f64)> {
    (0..4).map(|i| {
        let (方, 載) = 赤道四方小計_載[i];
        let 算: f64 = 赤道宿度[i * 7..(i + 1) * 7].iter().map(|x| x.度).sum();
        (方, 載, 算, 算 - 載)
    }).collect()
}

pub fn 置閏(年: i32, k: 勘, n: usize) -> Vec<閏位> {
    let 朔: Vec<f64> = 定朔(年, k, n).iter().map(|d| d.定).collect();
    let (日0, 分0) = 天正冬至(年, k);
    let mut 总 = 日0 as f64 * 日周 as f64 + 分0 as f64;
    let mut 氣 = Vec::with_capacity(2 * n + 2);
    for _ in 0..(2 * n + 2) { 氣.push(总); 总 += 氣策; }
    let 中氣: Vec<f64> = 氣.iter().step_by(2).cloned().collect();
    (0..朔.len() - 1).map(|i| {
        let c = 中氣.iter().filter(|&&x| 朔[i] <= x && x < 朔[i + 1]).count();
        閏位 { 月: i + 1, 無中氣: c == 0, 定朔: 朔[i], 含中氣: c }
    }).collect()
}

pub fn 黃道宿度_異表校(年: i32, k: 勘) -> Vec<(&'static str, f64, f64, f64)> {
    let 推 = 推黃道宿度(年, k);
    黃道宿度.iter().map(|x| {
        let p = 推.iter().find(|t| t.0 == x.名).map(|t| t.1).unwrap_or(0.0);
        (x.名, p, x.度, p - x.度)
    }).collect()
}

pub fn 立成(三: 三次差, n: usize, 步: f64, 号: f64) -> Vec<(usize, f64, f64)> {
    let h = 步;
    let mut 加分立差 = 号 * 三.立差 * 6.0 * h * h * h;
    let mut 平立合差 = 号 * (三.平差 * 2.0 * h * h + 三.立差 * 6.0 * h * h * h);
    let mut 加分 = 三.定差 * h + 号 * (三.平差 * h * h + 三.立差 * h * h * h);
    let mut 積 = 0.0f64;
    let _ = &mut 加分立差;
    (0..=n).map(|i| {
        let r = (i, 加分, 積);
        積 += 加分;
        加分 += 平立合差;
        平立合差 += 加分立差;
        r
    }).collect()
}

pub fn 立成_验(三: 三次差, n: usize, 步: f64, 号: f64) -> f64 {
    let f = |x: f64| (三.定差 + 号 * (三.立差 * x + 三.平差) * x) * x;
    立成(三, n, 步, 号).iter()
        .map(|&(i, _, 積)| (積 - f(i as f64 * 步)).abs())
        .fold(0.0, f64::max)
}



pub fn 天正冬至(年: i32, k: 勘) -> (i32, f64) { // 原文 余 i64 → 今修 f64
    let 积 = 中積(年, k);

    let 余 = if 年 <= 曆元 {
        (旬周 as f64 - (积 - 氣應).rem_euclid(旬周 as f64)).rem_euclid(旬周 as f64)
    } else {
        (积 + 氣應).rem_euclid(旬周 as f64)
    };

    let 周f = 日周 as f64;
    (((余 - 余 % 周f) / 周f) as i32, 余.rem_euclid(周f)) // 原文 整除·整餘 → 今修 浮点（同 py 之 // 與 %）
}

pub fn 次氣(年: i32, k: 勘, n: usize) -> Vec<(i64, f64)> {
    let (日, 分) = 天正冬至(年, k);

    let mut 总 = 日 as f64 * 日周 as f64 + 分 as f64;
    (0..n).map(|_| {
        let r = (((总 / 日周 as f64).floor()) as i64).rem_euclid(紀法);

        let f = 总.rem_euclid(日周 as f64);
        总 += 氣策;

        (r, f)
    }).collect()
}

pub fn 天正經朔(年: i32, k: 勘) -> (i32, f64, f64, f64) { // 原文 积 i64 → 今修 f64
    let 积 = 中積(年, k);

    let (閏餘, 余) = if 年 <= 曆元 {
        let r = (朔實 - ((积 - 閏應) as f64).rem_euclid(朔實)).rem_euclid(朔實);

        let 冬 = (旬周 as f64 - (积 - 氣應).rem_euclid(旬周 as f64)).rem_euclid(旬周 as f64);
        (r, (冬 - r).rem_euclid(旬周 as f64))

    } else {
        let 通積 = (积 + 氣應) as f64;

        let r = ((积 + 閏應) as f64).rem_euclid(朔實);

        (r, (通積 - r).rem_euclid(旬周 as f64))
    };

    let 日 = (余 / 日周 as f64) as i32;
    (日, 余 - 日 as f64 * 日周 as f64, 閏餘, 积)
}


pub fn 沒日(氣日: f64, 氣分: f64) -> Option<f64> {
    if 氣分 < 沒限 { return None; }

    Some(氣日 + (氣策 - 氣分 * 15.0) / 氣盈)
}

pub fn 滅日(經朔日: f64, 朔分: f64) -> Option<f64> {
    if 朔分 > 朔虚 { return None; }

    Some(經朔日 + 朔分 * 30.0 / 朔虚)
}


pub fn 五行用事(年: i32, k: 勘) -> Vec<用事位> {
    const 表: [(&str, &str, i32, bool); 8] = [
        ("立春","木",3,false),("立夏","火",9,false),("立秋","金",15,false),("立冬","水",21,false),
        ("大寒後土","土",2,true),("穀雨後土","土",8,true),("大暑後土","土",14,true),
        ("霜降後土","土",20,true)];

    let (日0, 分0) = 天正冬至(年, k);
    let 基 = 日0 as f64 * 日周 as f64 + 分0 as f64;
    表.iter().map(|&(名, 行, i, 土)| {
        let 总 = 基 + 氣策 * i as f64 - if 土 { 土王策 } else { 0.0 };
        用事位 { 名, 行, 日: ((总 / 日周 as f64) as i64) % 紀法,
                 分: 总.rem_euclid(日周 as f64) }
    }).collect()
}
pub fn 中氣去經朔(年: i32, k: 勘, n: usize) -> Vec<f64> {
    let (_, _, 閏餘, _) = 天正經朔(年, k);

    let mut v = 閏餘;
    (0..n).map(|_| { let r = v / 日周 as f64;

        v = (v + 月閏()).rem_euclid(朔實); r }).collect()

}

pub fn 刻时(分: f64) -> String {
    let v = 分 * 12.0;

    let mut 辰數 = (v / 辰法) as i64;

    let mut 餘 = v - 辰數 as f64 * 辰法;
    let mut 初正 = "正";
    if 餘 >= 半辰法 { 辰數 += 1; 餘 -= 半辰法; 初正 = "初"; }

    let 刻 = (餘 / 刻法 + 0.5) as i64;

    format!("{}{}{}刻", 支[辰數.rem_euclid(12) as usize], 初正, 刻)
}



pub fn 入盈縮(閏餘: f64) -> f64 {
    2.0 * 半歲周 - 閏餘
}

pub fn 盈縮差(入歷分: f64) -> (f64, bool) {
    let 分 = 入歷分.rem_euclid(2.0 * 半歲周);
    let 盈否 = 分 < 半歲周;

    let x = if 盈否 { 分 } else { 分 - 半歲周 };
    let lim = if 盈否 { 盈初縮末限 } else { 縮初盈末限 };
    let p = if 盈否 { 盈 } else { 縮 };
    let L = (if x <= lim { x } else { 半歲周 - x }) / 10000.0;

    ((p.定差 - (p.立差 * L + p.平差) * L) * L / 1e8, 盈否)
}

pub fn 盈縮差_又術(入歷分: f64) -> (f64, bool) {
    let 分 = 入歷分.rem_euclid(2.0 * 半歲周);
    let 盈否 = 分 < 半歲周;
    let x = if 盈否 { 分 } else { 分 - 半歲周 };
    let lim = if 盈否 { 盈初縮末限 } else { 縮初盈末限 };
    let p = if 盈否 { 盈 } else { 縮 };
    let L = (if x <= lim { x } else { 半歲周 - x }) / 日周 as f64;
    let n = L as usize;
    let 表 = 立成(p, n + 2, 1.0, -1.0);
    ((表[n].2 + 表[n].1 * (L - n as f64)) / 1e8, 盈否)
}

pub fn 冬至赤道日度(年: i32, k: 勘) -> (f64, &'static str, f64) {
    let 积 = 中積(年, k);
    let 周 = 周天分於(年, k);
    let 余 = if 年 <= 曆元 {
        (周 - (积 - 周應).rem_euclid(周)).rem_euclid(周)
    } else {
        (积 + 周應).rem_euclid(周)
    };
    let 度 = 余 as f64 / 日周 as f64;
    let (宿, 宿度) = 命宿於(度, &赤道宿度, Some(("虚", 6.0)));
    (度, 宿, 宿度)
}

pub fn 四正赤道日度(年: i32, k: 勘) -> Vec<(&'static str, &'static str, f64)> {
    let (度, _, _) = 冬至赤道日度(年, k);

    ["冬至", "春正", "夏至", "秋正"].iter().enumerate().map(|(i, &名)| {
        let (宿, 宿度) = 命宿於(度 + i as f64 * 象限, &赤道宿度, Some(("虚", 6.0)));

        (名, 宿, 宿度)
    }).collect()
}

pub fn 四正赤道宿積度(年: i32, k: 勘) -> Vec<(&'static str, f64)> {
    let (_, 冬宿, 冬宿度) = 冬至赤道日度(年, k);
    let 名: Vec<&str> = 赤道宿度.iter().map(|x| x.名).collect();
    let i0 = 名.iter().position(|&n| n == 冬宿).unwrap_or(0);
    let 全 = |n: &str| 赤道宿度.iter().find(|x| x.名 == n).map(|x| x.度).unwrap_or(0.0);
    let mut s = 全(冬宿) - 冬宿度;

    (1..29).map(|kk| {
        let j = (i0 + kk) % 28;
        let r = (赤道宿度[j].名, s);
        s += 赤道宿度[j].度;
        r
    }).collect()
}

pub fn 推黃道宿度(年: i32, k: 勘) -> Vec<(&'static str, f64)> {
    let 積 = 四正赤道宿積度(年, k);
    let 黃積: Vec<f64> = 積.iter().map(|&(_, x)| 赤道積度轉黃道(x)).collect();
    (0..28).map(|i| (積[i].0, (黃積[(i + 1) % 28] - 黃積[i]).rem_euclid(周天度))).collect()
}

pub fn 冬至加時黃道日度(年: i32, k: 勘) -> (f64, &'static str) {
    let (_, 宿, 赤宿度) = 冬至赤道日度(年, k);

    (赤道積度轉黃道(赤宿度), 宿)
}

pub fn 四正加時黃道日度(年: i32, k: 勘) -> (Vec<(&'static str, &'static str, f64)>, f64) {
    let (黃宿度, 宿) = 冬至加時黃道日度(年, k);

    let 基 = 黃道積度於(宿, 黃宿度);
    let 定象 = 四正定象度(年, k);
    (["冬至", "春正", "夏至", "秋正"].iter().enumerate().map(|(i, &名)| {
        let (s, d) = 命宿於(基 + i as f64 * 定象, &黃道宿度, None);
        (名, s, d)
    }).collect(), 定象)
}

pub fn 四正晨前夜半日度(年: i32, k: 勘) -> Vec<(&'static str, f64, f64, f64)> {
    let (四正, _) = 四正加時黃道日度(年, k);
    let 氣 = 次氣(年, k, 24);
    let mut 出 = Vec::with_capacity(4);
    for (i, (名, 宿, 宿度)) in 四正.iter().enumerate() {
        let (日, 分) = 氣[i * 6];
        let 總 = 日 as f64 * 日周 as f64 + 分;
        let 定總 = if i % 2 == 0 { 總 } else {
            let (差, 盈否) = 盈縮差(i as f64 * 6.0 * 氣策);
            if 盈否 { 總 - 差 * 日周 as f64 } else { 總 + 差 * 日周 as f64 }
        };
        let 日下分 = 定總.rem_euclid(日周 as f64);

        let 加時 = 黃道積度於(宿, *宿度);
        let 夜半 = 加時 - 日下分 * 太陽行度(定總.rem_euclid(2.0 * 半歲周)) / 日周 as f64;

        出.push((*名, 定總 / 日周 as f64, 日下分, 夜半));
    }
    出
}

pub fn 逐日夜半黃道日度(起夜半度: f64, 相距日: usize, 相距度: f64, 行度率: &[f64]) -> Vec<f64> {
    if 相距日 == 0 { return vec![]; }

    let 累: f64 = 行度率[..相距日].iter().sum();
    let 日差 = (相距度 - 累) / 相距日 as f64;

    let mut 度 = 起夜半度;
    (0..相距日).map(|k| {
        let r = 度.rem_euclid(周天度);
        度 += 行度率[k] + 日差;
        r
    }).collect()
}

pub fn 每日午中黃道日度(晨前夜半黃道日度: f64, 行定度: f64) -> f64 {
    晨前夜半黃道日度 + 行定度 / 2.0


}

pub fn 每日午中黃道積度(二至加時黃道日度: f64, 午中黃道日度: f64) -> f64 {
    (午中黃道日度 - 二至加時黃道日度).rem_euclid(周天度)
}

pub fn 黃道積度轉赤道(L: f64) -> f64 {
    let L = L.rem_euclid(周天度);
    let q = (L / 象限) as i64;
    let r = L - q as f64 * 象限;

    let a = if q % 2 == 0 { 插(&赤道積度, r) } else { 反插(&赤道積度, r) };

    (q as f64 * 象限 + a).rem_euclid(周天度)
}

pub fn 入十二次時刻(入次積度: f64, 晨前夜半日度: f64, 日行定度: f64) -> (f64, String) {
    let 分 = (入次積度 - 晨前夜半日度) * 日周 as f64 / 日行定度;
    (分, 刻时(分))
}



pub fn 入轉(积: f64, 閏餘: f64, 年: i32) -> f64 { // 原文 积 i64 → 今修 f64
    if 年 <= 曆元 {
        let v = (积 as f64 + 閏餘 - 轉應).rem_euclid(轉終分);
        (轉終分 - v).rem_euclid(轉終分)
    } else {
        (积 as f64 + 轉應 - 閏餘).rem_euclid(轉終分)
    }
}


pub fn 遲疾差(入轉分: f64) -> (f64, bool, f64) {
    let 转 = 入轉分.rem_euclid(轉終分);
    let 疾否 = 转 < 轉中;
    let 歷 = if 疾否 { 转 } else { 转 - 轉中 };

    let L = 歷 / 日周 as f64 * 限數;
    let Lx = if L <= 初限 { L } else { 中限 - L };

    let i = ((转 / 日周 as f64) as usize).min(27);
    ((遲疾.定差 - (遲疾.立差 * Lx + 遲疾.平差) * Lx) * Lx / 1e8, 疾否, 轉定度[i])
}

pub fn 遲疾差_又術(入轉分: f64) -> (f64, bool) {
    let 转 = 入轉分.rem_euclid(轉終分);
    let 疾否 = 转 < 轉中;
    let 歷 = if 疾否 { 转 } else { 转 - 轉中 };
    let L = 歷 / 日周 as f64 * 限數;
    let Lx = if L <= 初限 { L } else { 中限 - L };
    let n = Lx as usize;
    let 表 = 立成(遲疾, n + 2, 1.0, -1.0);
    ((表[n].2 + 表[n].1 * (Lx - n as f64)) / 1e8, 疾否)
}

pub fn 定朔(年: i32, k: 勘, n: usize) -> Vec<朔位> {
    let (日, 分, 閏餘, 积) = 天正經朔(年, k);
    let mut 盈歷 = 入盈縮(閏餘);
    let mut 轉歷 = 入轉(积, 閏餘, 年);
    let mut 經总 = 日 as f64 * 日周 as f64 + 分;
    (0..n).map(|_| {
        let (s, 盈否) = 盈縮差(盈歷);
        let (c, 疾否, 行度) = 遲疾差(轉歷);

        let sv = if 盈否 {  s } else { -s };
        let cv = if 疾否 { -c } else {  c };

        let 改正 = (sv + cv) * 限分 / 遲疾限下行度(行度);

        let r = 朔位 { 經: 經总, 定: 經总 + 改正,
                       盈縮: s, 盈否, 遲疾: c, 疾否, 行度, 改正 };
        經总 += 朔實; 盈歷 += 朔實;
        轉歷 = (轉歷 + 朔實).rem_euclid(轉終分);
        r
    }).collect()
}

pub fn 定朔弦望加時日月度(年: i32, k: 勘, n: usize)
        -> Vec<(usize, f64, (&'static str, f64), f64, (&'static str, f64))> {
    let (黃宿度, 冬宿) = 冬至加時黃道日度(年, k);
    let 基 = 黃道積度於(冬宿, 黃宿度);
    let (_, _, 閏餘, _) = 天正經朔(年, k);
    let mut 盈歷 = 入盈縮(閏餘);
    let 朔 = 定朔(年, k, n);
    (0..n).map(|i| {
        let 入歷 = 盈歷 + 朔[i].改正;
        let (差, 盈否) = 盈縮差(入歷);
        let 中積 = 入歷.rem_euclid(2.0 * 半歲周);
        let 定積 = 中積 / 日周 as f64 + if 盈否 { 差 } else { -差 };
        盈歷 += 朔實;
        (i, 定積, 命宿於((基 + 定積).rem_euclid(周天度), &黃道宿度, None),
         定積, 命宿於((基 + 定積).rem_euclid(周天度), &黃道宿度, None))
    }).collect()
}

pub fn 定朔弦望加時赤道月度(黃道月行定積度: f64, 年: i32, k: 勘)
        -> (f64, (&'static str, f64)) {
    let 赤定積 = 黃道積度轉赤道(黃道月行定積度);
    let (冬赤, _, _) = 冬至赤道日度(年, k);
    (赤定積, 命宿於(冬赤 + 赤定積, &赤道宿度, Some(("虚", 6.0))))
}

pub fn 朔後平交(积: f64, 閏餘: f64, 年: i32) -> (f64, f64) { // 原文 积 i64 → 今修 f64
    let 交汎 = 入交(积, 閏餘, 年);
    let 平交日 = (交終分 - 交汎) / 日周 as f64;
    (平交日, (入轉(积, 閏餘, 年) + 平交日 * 日周 as f64).rem_euclid(轉終分))
}
pub fn 正交日辰(年: i32, k: 勘) -> (i64, f64, f64) {
    let (日, 分0, 閏餘, 积) = 天正經朔(年, k);
    let (平交日, 平交入轉) = 朔後平交(积, 閏餘, 年);
    let (c, 疾否, 行度) = 遲疾差(平交入轉);
    let 改 = (if 疾否 { -c } else { c }) * 限分 / 遲疾限下行度(行度);
    let 总 = 日 as f64 * 日周 as f64 + 分0 + 平交日 * 日周 as f64 + 改;
    (((总 / 日周 as f64) as i64) % 紀法, 总.rem_euclid(日周 as f64), 平交日)
}
pub fn 正交黃道月度(年: i32, k: 勘) -> (f64, f64) {
    let (_, _, 閏餘, 积) = 天正經朔(年, k);
    let (平交日, _) = 朔後平交(积, 閏餘, 年);
    let 經朔中積 = 入盈縮(閏餘) / 日周 as f64;
    let 距後度 = 平交日 * 月平行;
    ((經朔中積 + 距後度).rem_euclid(周天度), 距後度)
}
pub fn 正交二至後限(冬至距正交積度: f64) -> (f64, bool) {
    let d = 冬至距正交積度.rem_euclid(周天度);
    let 冬至後 = d <= 半歲周日;
    let v = if 冬至後 { d } else { d - 半歲周日 };
    (if v <= 象限 { v } else { 半歲周日 - v }, 冬至後)
}
pub fn 定差距差定限度(初末限: f64, 冬至後: bool) -> (f64, f64, f64) {
    let 定差 = 初末限 * 14.66 / 象限;
    let v = 24.0 * 定差 / 14.66;
    (定差, 14.66 - 定差, if 冬至後 { 98.0 - v } else { 98.0 + v })
}


pub fn 四正赤道宿度(年: i32, k: 勘) -> Vec<(&'static str, &'static str, f64)> {
    四正赤道日度(年, k)
}

pub fn 月離赤道正交宿度(年: i32, k: 勘)
        -> (f64, &'static str, f64, &'static str, bool, f64) {
    let (黃道正交, _) = 正交黃道月度(年, k);
    let d = 黃道正交.rem_euclid(周天度);
    let 冬至後 = d <= 半歲周日;
    let v = if 冬至後 { d } else { d - 半歲周日 };
    let 在初限 = v <= 象限;
    let (限, _) = 正交二至後限(黃道正交);
    let (_, 距差, _) = 定差距差定限度(限, 冬至後);
    let (度, _, _) = 冬至赤道日度(年, k);
    let 基 = 度 + if 冬至後 { 1.0 } else { 3.0 } * 象限;
    let 积 = if 冬至後 {
        if 在初限 { 基 + 距差 } else { 基 - 距差 }
    } else {
        if 在初限 { 基 - 距差 } else { 基 + 距差 }
    };
    let (宿, 宿度) = 命宿於(积, &赤道宿度, Some(("虚", 6.0)));
    (积, 宿, 宿度, if 冬至後 { "春正" } else { "秋正" }, 在初限, 距差)
}

pub fn 正交後赤道宿積度(年: i32, k: 勘) -> Vec<(&'static str, f64, &'static str, f64)> {
    let (_, 宿, 宿度, _, _, _) = 月離赤道正交宿度(年, k);
    let 名: Vec<&str> = 赤道宿度.iter().map(|x| x.名).collect();
    let i0 = 名.iter().position(|&x| x == 宿).unwrap_or(0);
    let mut s = 赤道宿度[i0].度 - 宿度;
    (1..29).map(|kk| {
        let j = (i0 + kk) % 28;
        let 段 = (s / 象限) as usize;
        let 交後 = s - 段 as f64 * 象限;
        let 交名 = ["正交後", "半交後", "中交後", "半交後"][段 % 4];
        let 在初 = 交後 <= 半象;
        let 限 = if 在初 { 交後 } else { 象限 - 交後 };
        let r = (赤道宿度[j].名, s, 交名, if 在初 { 限 } else { -限 });
        s += 赤道宿度[j].度;
        r
    }).collect()
}
pub fn 白道出入赤道(定差: f64, 冬至後: bool) -> (f64, f64) {
    let v = 定差 * 25.0 / 61.0;
    let 内外度 = if 冬至後 { 23.90 - v } else { 23.90 + v };
    (内外度, 内外度 / 周天六之一)
}
pub fn 白道去極度(交後初末限: f64, 白定差: f64, 正交後: bool) -> (f64, f64) {
    let 白道積 = 象限 - 交後初末限;
    let n = ((if 白道積 < 0.0 { 0.0 } else { 白道積 }) as usize).min(積差.len() - 2);
    let 差率 = 積差[n + 1] - 積差[n];
    let 積 = 積差[n] + (白道積 - n as f64) * 差率;
    let 内外度 = (周天六之一 - 積) * 白定差;
    (if 正交後 { 象限 + 内外度 } else { 象限 - 内外度 }, 内外度)
}

pub fn 每交白道積度及宿次(年: i32, k: 勘) -> Vec<(&'static str, f64, f64)> {
    let (黃道正交, _) = 正交黃道月度(年, k);
    let (限, 冬至後) = 正交二至後限(黃道正交);
    let (_, _, 定限度) = 定差距差定限度(限, 冬至後);
    let 積 = 正交後赤道宿積度(年, k);
    let 定積: Vec<(&str, f64)> = 積.iter().map(|&(宿, 赤積, 交名, 初末)| {
        let 定差 = (定限度 - 初末.abs()) * 初末.abs() / 1000.0;
        let 加 = 交名 == "正交後" || 交名 == "中交後";
        (宿, if 加 { 赤積 + 定差 } else { 赤積 - 定差 })
    }).collect();
    (0..28).map(|i| {
        let (宿, v) = 定積[i];
        (宿, v, (定積[(i + 1) % 28].1 - v).rem_euclid(周天度))
    }).collect()
}

pub fn 定朔弦望加時白道月度(月離赤道正交積度: f64, 加時赤道月度: f64, 定限度: f64)
        -> (f64, f64, &'static str, f64) {
    let 正交後 = (加時赤道月度 - 月離赤道正交積度).rem_euclid(周天度);
    let 段 = (正交後 / 象限) as usize;
    let 交後 = 正交後 - 段 as f64 * 象限;
    let 名 = ["正交後", "半交後", "中交後", "半交後"][段 % 4];
    let 在初 = 交後 <= 半象;
    let 限 = if 在初 { 交後 } else { 象限 - 交後 };
    let 定差 = (定限度 - 限) * 限 / 1000.0;
    let 加 = 名 == "正交後" || 名 == "中交後";
    let 定積 = if 加 { 正交後 + 定差 } else { 正交後 - 定差 };
    ((月離赤道正交積度 + 定積).rem_euclid(周天度), 定差, 名,
     if 在初 { 限 } else { -限 })
}

pub fn 定朔弦望夜半晨昏入轉(經朔入轉: f64, 加減差: f64, 日下分: f64,
                            晨分: f64, 昏分: f64) -> (f64, f64, f64, f64) {
    let 加時 = (經朔入轉 + 加減差).rem_euclid(轉終分);
    let 夜半 = (加時 - 日下分).rem_euclid(轉終分);
    (加時, 夜半, (夜半 + 晨分).rem_euclid(轉終分), (夜半 + 昏分).rem_euclid(轉終分))
}

pub fn 夜半月度(日下分: f64, 入轉日: f64, 加時定積度: f64) -> f64 {
    加時定積度 - 日下分 * 轉定度於(入轉日) / 日周 as f64
}

pub fn 晨昏月度(晨昏分: f64, 夜半入轉日: f64, 夜半定積度: f64) -> f64 {
    夜半定積度 + 晨昏分 * 轉定度於(夜半入轉日) / 日周 as f64
}

pub fn 逐日晨昏白道宿次(起晨昏度: f64, 相距日: usize, 相距度: f64, 起入轉日: f64) -> Vec<f64> {
    if 相距日 == 0 { return vec![]; }
    let 轉: Vec<f64> = (0..相距日).map(|k| 轉定度於(起入轉日 + k as f64)).collect();
    let 日差 = (相距度 - 轉.iter().sum::<f64>()) / 相距日 as f64;
    let mut 度 = 起晨昏度;
    (0..相距日).map(|k| {
        let r = 度.rem_euclid(周天度);
        度 += 轉[k] + 日差;
        r
    }).collect()
}


pub fn 去極度(黃道積度: f64) -> (f64, f64, bool) {
    let (限, 外) = 入限(黃道積度);

    let n = 內外度.len();
    let mut 赤道内外 = if 限 < 91.0 { 插(&內外度, 限) }
                else { 內外度[n - 1] * (91.3125 - 限) / 0.3125 };
    if 赤道内外 < 0.0 { 赤道内外 = 0.0; }

    (if 外 { 象限 + 赤道内外 } else { 象限 - 赤道内外 }, 赤道内外, 外)
}
pub fn 半晝夜分(黃道積度: f64) -> f64 {
    let (限, 外) = 入限(黃道積度);
    let n = 冬晝.len();
    let 夏: Vec<f64> = 冬晝.iter().map(|&v| 半日周 - v).collect();
    let t: &[f64] = if 外 { &冬晝 } else { &夏 };
    if 限 < 91.0 { 插(t, 限) } else { t[n - 1] + (t[n - 1] - t[n - 2]) * (限 - 91.0) }
}
pub fn 日出入晨昏(半夜分: f64) -> (f64, f64, f64, f64) {
    let 日出 = 半夜分;
    let 日入 = 日周 as f64 - 日出;
    (日出, 日入, 日出 - 昏明, 日入 + 昏明)
}
pub fn 晝夜刻(半夜分: f64) -> (f64, f64) {
    let 夜 = 半夜分 * 2.0 / 100.0;
    (100.0 - 夜, 夜)
}
pub fn 更點率(晨分: f64) -> (f64, f64) {
    let 更率 = 晨分 * 2.0 / 5.0;
    (更率, 更率 / 5.0)
}
pub fn 更點辰刻(更: i32, 點: i32, 昏分: f64, 更率: f64, 點率: f64) -> String {
    刻时((昏分 + (更 - 1) as f64 * 更率 + (點 - 1) as f64 * 點率).rem_euclid(日周 as f64))
}
pub fn 距中度更差度(晨分: f64) -> (f64, f64, f64) {
    let 距中分 = 日周 as f64 / 2.0 - 晨分;

    let 距中度 = 距中分 * 恒星日度 / 日周 as f64;

    (距中分, 距中度, (半恒星日度 - 距中度) * 2.0 / 5.0)
}
pub fn 昏明五更中星(晨分: f64, 午中赤道日度: f64) -> Vec<String> {
    let (_, 距中度, 更差度) = 距中度更差度(晨分);
    let mut v = 午中赤道日度 + 距中度;
    (0..6).map(|_| {
        let (宿, 度) = 命宿於(v, &赤道宿度, Some(("虚", 6.0)));
        v += 更差度;
        format!("{}{:.2}度", 宿, 度)
    }).collect()
}
pub fn 九服漏刻(去赤道内外度: f64, 至夜刻: f64) -> (f64, f64, f64) {
    let 至差刻 = (至夜刻 - 50.0).abs();

    let v = 去赤道内外度 * 至差刻 * 10.0 / 239.0;
    let 夜刻 = 50.0 + if 去赤道内外度 >= 0.0 { -v } else { v.abs() };
    (夜刻, 100.0 - 夜刻, 至差刻)
}



pub fn 入交(积: f64, 閏餘: f64, 年: i32) -> f64 { // 原文 积 i64 → 今修 f64
    if 年 <= 曆元 {
        let v = (积 as f64 + 閏餘 - 交應).rem_euclid(交終分);
        (交終分 - v).rem_euclid(交終分)
    } else {
        (积 as f64 + 交應 - 閏餘).rem_euclid(交終分)
    }
}

pub fn 定朔望夜半入交(入交汎日: f64, 經朔望小餘: f64, 大月: bool) -> (f64, f64) {
    let 夜半 = (入交汎日 - 經朔望小餘).rem_euclid(交終分);
    let 次 = (夜半 + if 大月 { 2.0 } else { 1.0 } * 日周 as f64 + 7877.76).rem_euclid(交終分);
    (夜半, 次)
}
pub fn 交定度(入交分: f64, 盈縮: f64, 盈否: bool) -> f64 {
    let 交常 = (入交分 / 日周 as f64) * 月平行;

    (交常 + if 盈否 { 盈縮 } else { -盈縮 }).rem_euclid(交終度)
}
pub fn 食甚定分(定分: f64, 月食: bool) -> (f64, f64, &'static str) {
    let 半 = 日周 as f64 / 2.0;
    if !月食 {
        let 中前 = 定分 < 半;
        let x = if 中前 { 半 - 定分 } else { 定分 - 半 };

        let 時差 = (x * (半 - x)) / 100.0 / 96.0;
        let 甚 = (if 中前 { 定分 - 時差 } else { 定分 + 時差 }).rem_euclid(日周 as f64);
        return (甚, x + 時差, if 中前 { "中前" } else { "中後" });
    }
    let q = 日周 as f64 / 4.0;
    let (x, 位) = if 定分 <= q          { (定分,        "卯前") }
             else if 定分 <= 半         { (半 - 定分,   "卯後") }
             else if 定分 <= 3.0 * q    { (定分 - 半,   "酉前") }
             else                       { (日周 as f64 - 定分, "酉後") };
    let 時差 = (x * x) / 100.0 / 478.0;
    let 甚 = (if 定分 < 半 { 定分 + 時差 } else { 定分 - 時差 }).rem_euclid(日周 as f64);
    (甚, x + 時差, 位)
}
pub fn 南北差(定度: f64, 距午定分: f64, 半晝: f64) -> (f64, i32) {
    let L = if 定度 <= 象限 { 定度 } else { 半歲周日 - 定度 };
    let 汎 = 4.46 - (L * L) / 1870.0;

    let 減 = if 半晝 != 0.0 { 汎 * 距午定分 / 半晝 } else { 0.0 };
    if 減 <= 汎 { (汎 - 減, 1) } else { (減 - 汎, -1) }
}
pub fn 東西差(定度: f64, 距午定分: f64) -> (f64, i32) {
    let 汎 = (定度 * (半歲周日 - 定度)) / 1870.0;
    let 定 = 汎 * 距午定分 / (日周 as f64 / 4.0);
    if 定 > 汎 { (2.0 * 汎 - 定, -1) } else { (定, 1) }
}
pub fn 日食去交(交定: f64, 正交限: f64, 中交限: f64) -> (f64, bool, bool) {
    let a = (交定 - 中交限).abs();
    let (a陰, a前) = (交定 > 中交限, 交定 <= 中交限);
    let b = (交定 - 正交限).abs();
    let (b陰, b前) = (交定 <= 正交限, 交定 <= 正交限);
    if a <= b { (a, a陰, a前) } else { (b, b陰, b前) }
}
pub fn 月食去交(交定: f64) -> (f64, bool, &'static str) {
    let 陰 = 交定 > 交中度;
    let v = if 陰 { 交定 - 交中度 } else { 交定 };
    if v <= 後準 { return (v, 陰, "後"); }
    if v >= 前準 { return (交中度 - v, 陰, "前"); }
    (v, 陰, "—")
}
pub fn 食分(去交: f64, 陰: bool, 月食: bool) -> f64 {
    let 限 = if 月食 { 月食限 } else if 陰 { 日食陰歷限 } else { 日食陽歷限 };
    let 法 = if 月食 { 月食定法 } else if 陰 { 日食陰歷定法 } else { 日食陽歷定法 };
    if 去交 >= 限 { 0.0 } else { (限 - 去交) * 100.0 / 法 }
}
pub fn 定用分(食分值: f64, 行度: f64, 月食: bool) -> f64 {
    let (上, 因) = if 月食 { (30.0, 4920.0) } else { (20.0, 5740.0) };

    let v = 食分值 * (上 - 食分值);
    if v <= 0.0 { 0.0 } else { v.sqrt() * 因 / 入定限行度(行度) }
}
pub fn 月食五限(食分值: f64, 行度: f64, 甚分: f64) -> 五限位 {
    let 用 = 定用分(食分值, 行度, true);
    let mut r = 五限位 { 定用: 用, 食甚: 甚分, ..Default::default() };
    if 食分值 <= 10.0 {
        r.初虧 = 甚分 - 用; r.復圓 = 甚分 + 用; return r;
    }
    let 既内值 = 食分值 - 10.0;
    let v = 既内值 * (10.0 - 既内值);
    let 内分 = if v > 0.0 { v.sqrt() * 4920.0 / 入定限行度(行度) } else { 0.0 };
    let 外分 = 用 - 内分;
    r.初虧 = 甚分 - 用;   r.食既 = r.初虧 + 外分;
    r.生光 = 甚分 + 内分; r.復圓 = 甚分 + 内分 + 外分;
    r.既内 = 内分; r.既外 = 外分; r.既 = true;
    r
}

pub fn 月食入更點(晨分: f64, 諸分: &[f64]) -> Vec<(f64, i32, i32)> {
    let 更法 = 晨分 * 2.0 / 5.0;
    let 點法 = 更法 / 5.0;
    let 昏分 = 日周 as f64 - 晨分;
    諸分.iter().map(|&v| {
        let x = if v >= 昏分 { v - 昏分 }
                else if v <= 晨分 { v + 晨分 }
                else { return (v, -1, -1); };
        let 更 = (x / 更法) as i32;
        let 點 = ((x - 更 as f64 * 更法) / 點法 + 0.5) as i32;
        (v, 更, 點)
    }).collect()
}
pub fn 食所起(食分值: f64, 陰: bool, 月食: bool) -> &'static str {
    if !月食 {
        if 食分值 >= 8.0 { return "初起正西，復於正東"; }
        return if 陰 { "初起西北，甚於正北，復於東北" } else { "初起西南，甚於正南，復於東南" };
    }
    if 食分值 >= 8.0 { return "初起正東，復於正西"; }
    if 陰 { "初起東南，甚於正南，復於西南" } else { "初起東北，甚於正北，復於西北" }
}
pub fn 帶食所見(食甚分: f64, 日出入分: f64, 初虧: f64, 復圓: f64,
                所食分: f64, 用分: f64,
                既内分: Option<f64>, 既外分: Option<f64>) -> Option<f64> {
    if !(初虧 <= 日出入分 && 日出入分 <= 復圓) || 用分 <= 0.0 { return None; }
    let 差 = (食甚分 - 日出入分).abs();
    if let (Some(内), Some(外)) = (既内分, 既外分) {
        if 外 > 0.0 {
            let v = (内 - 差) * 10.0 / 外;
            return Some(if v <= 10.0 { (10.0 - v).max(0.0) } else { 0.0 });
        }
    }
    let v = 所食分 - 差 * 所食分 / 用分;
    Some(if v > 0.0 { v } else { 0.0 })
}

pub fn 食甚宿次(食甚入盈縮歷定度: f64, 盈否: bool, 年: i32, 望: bool, k: 勘)
        -> (f64, (&'static str, f64)) {
    let mut 定積 = 食甚入盈縮歷定度 + if 盈否 { 0.0 } else { 半歲周日 };
    if 望 { 定積 += 半周天; }
    let (黃, 宿) = 冬至加時黃道日度(年, k);
    let 基 = 黃道積度於(宿, 黃);
    (定積, 命宿於((基 + 定積).rem_euclid(周天度), &黃道宿度, None))
}



pub fn 諸段(星: &str, 年: i32, k: 勘)
        -> (Vec<(&'static str, f64, f64, f64, f64)>, f64, f64) {
    let q = 平合定積(星, 年, k);
    let p = 率(星);
    let (mut 积日, mut 积度) = (q.定積, 0.0f64);
    let mut 出 = Vec::with_capacity(p.段.len());
    for g in p.段.iter() {
        出.push((g.名, 积日, 积度, g.初行率, g.限度));
        积日 += g.段日; 积度 += g.平度;
    }
    (出, 积日, 积度)
}
pub fn 平合(星: &str, 年: i32, k: 勘) -> (f64, f64) {
    let p = 率(星);
    let 积 = 中積(年, k) as f64;
    let 後合分 = if 年 <= 曆元 {
        (积 - p.合應).rem_euclid(p.周率)
    } else {
        p.周率 - (积 + p.合應).rem_euclid(p.周率)
    };
    (後合分 / 日周 as f64, 後合分)
}
pub fn 入歷(星: &str, 年: i32, k: 勘, 後合分: f64) -> f64 {
    let p = 率(星);
    let 积 = 中積(年, k) as f64;
    let v = if 年 <= 曆元 {
        let a = (积 - p.歷應).rem_euclid(p.歷率);
        (p.歷率 - a).rem_euclid(p.歷率) + 後合分
    } else {
        (积 + p.歷應 + 後合分).rem_euclid(p.歷率)
    };
    v.rem_euclid(p.歷率) / p.度率
}

pub fn 五星盈縮差(星: &str, 入歷度: f64) -> (f64, bool) {
    let p = 率(星);
    let v = 入歷度.rem_euclid(歷度);
    let 盈否 = v < 歷中;
    let h = if 盈否 { v } else { v - 歷中 };
    let 限 = if 星 == "火" { if 盈否 { 火盈初限 } else { 火縮初限 } } else { 象限 };

    let L = if h <= 限 { h } else { 歷中 - h };
    let (立, 平, 定) = if 盈否 { (p.盈立差, p.盈平差, p.盈定差) }
                       else    { (p.縮立差, p.縮平差, p.縮定差) };
    ((定 + (立 * L + 平) * L) * L / 1e8, 盈否)
}

pub fn 五星盈縮差_又術(星: &str, 入歷度: f64) -> (f64, bool) {
    let p = 率(星);
    let v = 入歷度.rem_euclid(歷度);
    let 盈否 = v < 歷中;
    let h = if 盈否 { v } else { v - 歷中 };
    let 限 = if 星 == "火" { if 盈否 { 火盈初限 } else { 火縮初限 } } else { 象限 };
    let L = if h <= 限 { h } else { 歷中 - h };
    let 三 = if 盈否 { 三次差 { 立差: p.盈立差, 平差: p.盈平差, 定差: p.盈定差 } }
             else    { 三次差 { 立差: p.縮立差, 平差: p.縮平差, 定差: p.縮定差 } };
    let n = (L / 歷策) as usize;
    let 表 = 立成(三, n + 2, 歷策, 1.0);
    ((表[n].2 + 表[n].1 * (L - n as f64 * 歷策) / 歷策) / 1e8, 盈否)
}
pub fn 平合定積(星: &str, 年: i32, k: 勘) -> 平合位 {
    let (中積值, 後合分) = 平合(星, 年, k);
    let 入歷值 = 入歷(星, 年, k, 後合分);
    let (差, 盈否) = 五星盈縮差(星, 入歷值);
    let 定積 = 中積值 + if 盈否 { 差 } else { -差 };
    let (日0, 分0) = 天正冬至(年, k);
    let 总 = 日0 as f64 * 日周 as f64 + 分0 as f64 + 定積 * 日周 as f64;
    平合位 { 中積: 中積值, 入歷: 入歷值, 盈縮: 差, 盈否, 定積,
             日辰: 干支((总 / 日周 as f64) as i64), 分: 总.rem_euclid(日周 as f64) }
}

pub fn 平合諸段所在月日(星: &str, 年: i32, k: 勘) -> Vec<(&'static str, i32, f64)> {
    let (_, _, 閏餘, _) = 天正經朔(年, k);
    let 閏日 = 閏餘 / 日周 as f64;
    let 朔策 = 朔實 / 日周 as f64;
    let q = 平合定積(星, 年, k);
    let p = 率(星);
    let mut 积日 = q.定積;
    p.段.iter().map(|g| {
        let v = 积日 + 閏日;
        let 月數 = (v / 朔策).floor() as i32;
        let r = (g.名, 月數, v - 月數 as f64 * 朔策);
        积日 += g.段日;
        r
    }).collect()
}

pub fn 平合諸段加時定星(星: &str, 年: i32, k: 勘)
        -> Vec<(&'static str, f64, (&'static str, f64))> {
    let p = 率(星);
    let (_, 後合分) = 平合(星, 年, k);
    let 入歷0 = 入歷(星, 年, k, 後合分);
    let (黃, 冬宿) = 冬至加時黃道日度(年, k);
    let 基 = 黃道積度於(冬宿, 黃);
    let 倍 = match 星 { "金" => 2.0, "水" => 3.0, _ => 1.0 };
    let q = 平合定積(星, 年, k);
    let (mut 中星, mut 累限) = (0.0f64, 0.0f64);
    let _ = q;
    p.段.iter().map(|g| {
        let (差, 盈否) = 五星盈縮差(星, (入歷0 + 累限).rem_euclid(歷度));
        let 定星 = 中星 + (if 盈否 { 差 } else { -差 }) * 倍;
        let r = (g.名, 定星, 命宿於((基 + 定星).rem_euclid(周天度), &黃道宿度, None));
        中星 += g.平度; 累限 += g.限度;
        r
    }).collect()
}


pub fn 諸段初日夜半定星(初行率: f64, 加時分: f64, 加時定星: f64, 退: bool) -> f64 {
    let v = 初行率 * 加時分 / 日周 as f64;
    if 退 { 加時定星 + v } else { 加時定星 - v }
}
pub fn 諸段平行分(星: &str) -> Vec<f64> {
    率(星).段.iter().map(|s| if s.段日 != 0.0 { s.平度 / s.段日 } else { 0.0 }).collect()
}
pub fn 諸段增減差(星: &str) -> Vec<段差位> {
    let p = 率(星);
    let n = p.段.len();
    let 平 = 諸段平行分(星);
    let (mut 增, mut 初, mut 末, mut 差) =
        (vec![0.0; n], vec![0.0; n], vec![0.0; n], vec![0.0; n]);
    let mut 有 = vec![false; n];
    let 外三 = 星 == "木" || 星 == "火" || 星 == "土";

    for i in 0..n {
        let 名 = p.段[i].名;
        if 名.contains("伏") || 名.contains("退") || 前遲(星, 名) || 後遲(星, 名) { continue; }
        let 前 = if i > 0 { 平[i - 1] } else { 平[i] };
        let 後 = if i + 1 < n { 平[i + 1] } else { 平[i] };
        let g = (前 - 後).abs() * 2.0 / 10.0;
        let 前多後少 = i > 0 && i + 1 < n && 平[i - 1] > 平[i + 1];
        增[i] = g; 有[i] = true;
        初[i] = if 前多後少 { 平[i] + g } else { 平[i] - g };
        末[i] = if 前多後少 { 平[i] - g } else { 平[i] + g };

        差[i] = if p.段[i].段日 > 1.0 { g * 2.0 / (p.段[i].段日 - 1.0) } else { 0.0 };
    }
    for i in 0..n {
        let 名 = p.段[i].名;
        if !名.contains("退") { continue; }
        let v = 平[i];
        let g = if 外三 { (v * 6.0 / 10.0).abs() }
                else if 星 == "金" { (v * 3.0 / 10.0 / 2.0).abs() }
                else { (v / 2.0).abs() };
        let 晨 = 名.starts_with("晨");
        let a = v.abs();
        let 初絕 = if 外三 { if 晨 { a - g } else { a + g } }
                   else    { if 晨 { a + g } else { a - g } };
        let 号 = if v < 0.0 { -1.0 } else { 1.0 };
        增[i] = g; 有[i] = true;
        初[i] = 号 * 初絕; 末[i] = 号 * (2.0 * a - 初絕);
        差[i] = if p.段[i].段日 > 1.0 { g * 2.0 / (p.段[i].段日 - 1.0) } else { 0.0 };
    }
    for i in 0..n {
        let 名 = p.段[i].名;
        if 名.contains("退") { continue; }
        let v = 平[i];
        let mut 邻 = 0;
        if 名 == "合伏" && i + 1 < n && 有[i + 1] { 末[i] = 初[i+1] + 差[i+1] / 2.0; 邻 = 1; }
        else if 名.contains("伏") && i > 0 && 有[i-1] { 初[i] = 末[i-1] + 差[i-1] / 2.0; 邻 = 2; }
        else if 前遲(星, 名) && i > 0 && 有[i-1] { 初[i] = 末[i-1] - 2.0 * 差[i-1]; 邻 = 2; }
        else if 後遲(星, 名) && i + 1 < n && 有[i+1] { 末[i] = 初[i+1] - 2.0 * 差[i+1]; 邻 = 1; }
        if 邻 == 0 { continue; }
        let 有值 = if 名 == "合伏" || 邻 == 1 { 末[i] } else { 初[i] };
        let g = (有值 - v).abs();
        增[i] = g; 有[i] = true;
        if 名 == "合伏"   { 初[i] = if 末[i] < v { v + g } else { v - g }; }
        else if 邻 == 2   { 末[i] = if 初[i] < v { v + g } else { v - g }; }
        else              { 初[i] = if 末[i] < v { v + g } else { v - g }; }
        差[i] = if p.段[i].段日 > 1.0 { g * 2.0 / (p.段[i].段日 - 1.0) } else { 0.0 };
    }
    (0..n).map(|i| 段差位 {
        名: p.段[i].名, 平行分: 平[i], 增減差: 增[i],
        初日行: if 有[i] { 初[i] } else { 平[i] },
        末日行: if 有[i] { 末[i] } else { 平[i] },
        日差: 差[i],
    }).collect()
}
pub fn 每日星行(星: &str, 段序: usize, 上限: usize) -> Vec<f64> {
    let g = 諸段增減差(星);
    let p = 率(星);
    if 段序 >= g.len() { return vec![]; }
    let n = (p.段[段序].段日 as usize).min(上限);
    let 向 = if g[段序].初日行 > g[段序].末日行 { -1.0 } else { 1.0 };
    (0..n).map(|k| g[段序].初日行 + 向 * g[段序].日差 * k as f64).collect()
}

pub fn 每日星行宿次(星: &str, 段序: usize, 初日夜半定星: f64, 上限: usize)
        -> Vec<(usize, (&'static str, f64))> {
    let 行 = 每日星行(星, 段序, 上限);
    let mut 度 = 初日夜半定星;
    行.iter().enumerate().map(|(i, &v)| {
        let r = (i, 命宿於(度.rem_euclid(周天度), &黃道宿度, None));
        度 += v;
        r
    }).collect()
}
pub fn 見伏入盈縮歷(定積日: f64) -> (f64, bool) {
    let 歲周 = 歲實 as f64 / 日周 as f64;
    let d = 定積日.rem_euclid(歲周);
    let 盈否 = d <= 半歲周日;
    let v = if 盈否 { d } else { d - 半歲周日 };
    (if v <= 象限 { v } else { 半歲周日 - v }, 盈否)
}
pub fn 見伏行差(星: &str, 段初日星行分: f64, 段初日太陽行分: f64,
                退合: bool, 水夕伏晨見: bool) -> f64 {
    if 水夕伏晨見 { return 段初日太陽行分; }
    if 退合 && (星 == "金" || 星 == "水") { return 段初日星行分 + 段初日太陽行分; }
    (段初日星行分 - 段初日太陽行分).abs()
}
pub fn 定合見伏汎積(星: &str, 定積日: f64, 盈縮差值: f64, 盈否: bool,
                    行差: f64, 退合: bool) -> f64 {
    if 星 == "木" || 星 == "火" || 星 == "土" { return 定積日; }
    let 差 = 盈縮差值 * if 星 == "水" { 2.0 } else { 1.0 };
    let 日 = if 行差 != 0.0 { 差 / 行差 } else { 0.0 };
    if 退合 { 定積日 + if 盈否 { 日 } else { -日 } }
    else    { 定積日 - if 盈否 { 日 } else { -日 } }
}
pub fn 定合定積定星(星: &str, 年: i32, k: 勘, 退合: bool) -> 定合位 {
    let q = 平合定積(星, 年, k);
    let g = 諸段增減差(星);
    let 星行分 = g[0].初日行;
    let (太陽積, 太陽盈) = 太陽盈縮積(q.定積);
    let 日行 = 太陽行度(q.定積 * 日周 as f64);
    let 行差 = 見伏行差(星, 星行分, 日行, 退合, false);
    let 汎積 = 定合見伏汎積(星, q.定積, q.盈縮, q.盈否, 行差, 退合);
    let 距合差日 = if 行差 != 0.0 { 太陽積 / 行差 } else { 0.0 };
    let 距合差度 = 太陽積 - 距合差日 * 日行;
    let 外三 = 星 == "木" || 星 == "火" || 星 == "土";
    let 定積 = if 外三 {
        if 太陽盈 { 汎積 - 距合差日 } else { 汎積 + 距合差日 }
    } else {
        if 太陽盈 { 汎積 + 距合差日 } else { 汎積 - 距合差日 }
    };
    let (日0, 分0) = 天正冬至(年, k);
    let 总 = 日0 as f64 * 日周 as f64 + 分0 as f64 + 定積 * 日周 as f64;
    定合位 { 太陽積, 太陽盈, 行差, 汎積, 距合差日, 距合差度, 定積,
             定星: if 太陽盈 { 距合差度 } else { -距合差度 },
             日辰: 干支((总 / 日周 as f64) as i64), 分: 总.rem_euclid(日周 as f64) }
}

pub fn 徑求合伏定日(星: &str, 夜半黃道日度: f64, 星夜半黃道宿次: f64,
                    太陽行分: f64, 星行分: f64, 退合: bool,
                    次日日度: f64, 次日星宿次: f64) -> bool {
    if 星 == "木" || 星 == "火" || 星 == "土" {
        let 餘 = (星夜半黃道宿次 - 夜半黃道日度).rem_euclid(周天度);
        return 餘 <= 太陽行分;
    }
    if !退合 {
        let 餘 = (夜半黃道日度 - 星夜半黃道宿次).rem_euclid(周天度);
        return 餘 <= 星行分.abs();
    }
    let 今 = (星夜半黃道宿次 - 夜半黃道日度).rem_euclid(周天度);
    let 次 = (次日星宿次 - 次日日度).rem_euclid(周天度);
    今 > 0.0 && 今 < 象限 && 次 > 周天度 - 象限
}
pub fn 木火土定見伏(星: &str, 汎積: f64, 見: bool, 晨: bool, 行差: f64) -> f64 {
    let 歲周 = 歲實 as f64 / 日周 as f64;
    let v = (if 晨 { 汎積 + 91.31106 } else { 汎積 - 91.31106 }).rem_euclid(歲周);
    let w = if v <= 半歲周日 { v * v } else { (歲周 - v) * (歲周 - v) };
    let 度 = w / 75.0 / 100.0;
    let 日 = if 行差 != 0.0 { 度 * 率(星).伏見 / 15.0 / 行差 } else { 0.0 };
    if 見 { 汎積 + 日 } else { 汎積 - 日 }
}
pub fn 金水定見伏(星: &str, 汎積: f64, 見: bool, 晨: bool, 行差: f64,
                  太陽積: f64, 太陽盈: bool) -> f64 {
    let 日 = if 行差 != 0.0 { 太陽積 / 行差 } else { 0.0 };
    let 夕見晨伏 = (!晨 && 見) || (晨 && !見);
    let mut 常積 = if 夕見晨伏 { if 太陽盈 { 汎積 + 日 } else { 汎積 - 日 } }
                   else        { if 太陽盈 { 汎積 - 日 } else { 汎積 + 日 } };
    let 歲周 = 歲實 as f64 / 日周 as f64;
    常積 = 常積.rem_euclid(歲周);
    let 冬至後 = 常積 <= 半歲周日;
    let v = if 冬至後 { 常積 } else { 常積 - 半歲周日 };
    let w = if v <= 91.31106 { v * v } else { (半歲周日 - v) * (半歲周日 - v) };
    let 晨見夕伏 = (晨 && 見) || (!晨 && !見);
    let 法 = if (冬至後 && 晨見夕伏) || (!冬至後 && !晨見夕伏) { 18.0 } else { 75.0 };
    let 度 = w / 法 / 100.0;
    let d = if 行差 != 0.0 { 度 * 率(星).伏見 / 15.0 / 行差 } else { 0.0 };
    if 晨見夕伏 { if 冬至後 { 常積 + d } else { 常積 - d } }
    else        { if 冬至後 { 常積 - d } else { 常積 + d } }
}

