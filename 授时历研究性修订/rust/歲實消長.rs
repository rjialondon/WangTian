//! 授时历研究性修订。冬至发生年 1280 为原点，一格为 10⁻¹² 日。
//! 随版七案的整格定数由验器逐案传入。研究档的星历样本覆盖公元 400–1900。
pub const 日周: i64 = 1_000_000_000_000;

#[derive(Clone, Copy, Debug)]
pub struct 歲法 {
    pub 氣應: i64,
    pub 歲實: i64,
    pub 階距: i64,
    pub 階量: i64,
    pub 二次: i64,
    pub 差常: i64,
    pub 差斜: i64,
    pub 差曲: i64,
}

pub const 研究: 歲法 = 歲法 {
    氣應: 55_078_686_082_187,
    歲實: 365_242_815_313_146,
    階距: 0,
    階量: 0,
    二次: -33_240,
    差常: 6_756_517_657,
    差斜: -35_587_979,
    差曲: 48_429,
};

#[derive(Debug, PartialEq)]
pub struct 冬至 {
    pub 平積: i64,
    pub 消長: i64,
    pub 時差: i64,
    pub 總積: i64,
    pub 日序: i64,
    pub 日內: i64,
    pub 後一年長: i64,
}

impl 歲法 {
    fn 分解(self, 距: i64) -> (i64, i64, i64, i64) {
        let 階數 = if self.階距 == 0 {
            0
        } else {
            距.abs() / self.階距
        };
        let 平積 = 距 * self.歲實;
        let 消長 = self.二次 * 距 * 距 - 距.abs() * 階數 * self.階量;
        let 時差 = self.差常 + 距 * (self.差斜 + 距 * self.差曲);
        (平積, 消長, 時差, self.氣應 + 平積 + 消長 - 時差)
    }

    pub fn 推冬至(self, 年: i32) -> Option<冬至> {
        let 距 = i64::from(年) - 1280;
        if 距.abs() > 4000 || self.階距 < 0 {
            return None;
        }
        let (平積, 消長, 時差, 總積) = self.分解(距);
        let 旬餘 = 總積.rem_euclid(60 * 日周);
        Some(冬至 {
            平積,
            消長,
            時差,
            總積,
            日序: 旬餘 / 日周,
            日內: 旬餘 % 日周,
            後一年長: self.分解(距 + 1).3 - 總積,
        })
    }
}
