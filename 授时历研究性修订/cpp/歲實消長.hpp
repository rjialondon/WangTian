// 授时历研究性修订。随版七案，冬至发生年 1280 为原点，一格为 10⁻¹² 日。
#pragma once
#include <cstdint>
#include <optional>

namespace 望天 {
using 整數 = std::int64_t;

struct 歲法 {
    整數 氣應, 歲實, 階距, 階量, 二次, 差常, 差斜, 差曲;
};

inline constexpr 歲法 研究{55078686082187, 365242815313146, 0, 0, -33240,
                            6756517657, -35587979, 48429};

struct 冬至 {
    整數 平積, 消長, 時差, 總積, 日序, 日內, 後一年長;
};

// 研究档的星历样本覆盖公元 400–1900。
constexpr std::optional<冬至> 推冬至(std::int32_t 年, 歲法 法 = 研究) {
    if (年 < -2720 || 年 > 5280 || 法.階距 < 0) return std::nullopt;
    constexpr 整數 日周 = 1'000'000'000'000, 旬周 = 60 * 日周;
    const auto 分解 = [法](整數 距) {
        const auto 距算 = 距 < 0 ? -距 : 距;
        const auto 階數 = 法.階距 ? 距算 / 法.階距 : 0;
        const auto 平積 = 距 * 法.歲實;
        const auto 消長 = 法.二次 * 距 * 距 - 距算 * 階數 * 法.階量;
        const auto 時差 = 法.差常 + 距 * (法.差斜 + 距 * 法.差曲);
        return 冬至{平積, 消長, 時差, 法.氣應 + 平積 + 消長 - 時差, 0, 0, 0};
    };
    const 整數 距 = 年 - 1280;
    auto 數 = 分解(距);
    const auto 旬餘 = (數.總積 % 旬周 + 旬周) % 旬周;
    數.日序 = 旬餘 / 日周;
    數.日內 = 旬餘 % 日周;
    數.後一年長 = 分解(距 + 1).總積 - 數.總積;
    return 數;
}
} // namespace 望天
