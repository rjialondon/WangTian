#ifndef 數表_H
#define 數表_H
#define 赤道積度數 93
#define 積差數     93
#define 內外度數   92
#define 冬晝數     92
#define 宿數       28
#define 候數       24
extern const double 赤道積度[赤道積度數], 積差[積差數], 內外度[內外度數], 冬晝[冬晝數];
extern const double 周天六之一;
typedef struct { const char *名; double 度; } 宿位;
extern const 宿位 黃道宿度[宿數];
typedef struct { const char *氣; const char *候[3]; } 氣候位;
extern const 氣候位 七十二候[候數];
typedef struct { const char *名; double 段日, 平度, 限度, 初行率; } 段位;
typedef struct { const char *星; const 段位 *段; int 数;
                 double 周率, 周日, 歷率, 度率, 合應, 歷應, 伏見;
                 double 盈立差, 盈平差, 盈定差, 縮立差, 縮平差, 縮定差; } 星率位;
extern const 星率位 五星[5];
const 星率位 *率(const char *星);
extern const double 歷度, 歷中, 歷策, 火盈初限, 火縮初限;
#endif

#define 十二次數 12
extern const 宿位 赤道宿度[宿數];
typedef struct { const char *方; double 載; } 方小計;
extern const 方小計 赤道四方小計[4];
typedef struct { const char *宿; double 度; const char *次, *辰; } 次位;
extern const 次位 黃道十二次[十二次數];
