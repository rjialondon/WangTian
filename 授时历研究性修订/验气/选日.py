"""只按日期先列候选。原书对读、定刻反演、同器试影分开执行。"""
import argparse
from collections import defaultdict
from itertools import combinations
from pathlib import Path

from 验气 import 分, 材料, 读测日, 历序, 报时, 取商
from 试影 import 读影


def 按日配对(日序):
    """只用日序。键为两日序之和；不设季节分界，不查原书或时刻。"""
    若干 = defaultdict(list)
    if len(日序) < 2 or len(set(日序.values())) != len(日序):
        raise ValueError('至少需要两个不同测日，每个测日只能有一条记录')
    for 早, 晚 in combinations(sorted(日序, key=日序.get), 2):
        若干[日序[早]+日序[晚]].append((早,晚))
    return dict(sorted(若干.items(), key=lambda kv: (-len(kv[1]), kv[0])))


def 邻日取法(日序, 取对):
    """求实的两日之一与它同侧的前一天或后一天作法。"""
    反查 = {t:i for i,t in 日序.items()}
    结果 = []
    for 早,晚 in 取对:
        和 = 日序[早]+日序[晚]
        for 端 in (早,晚):
            日 = 日序[端]
            for 候 in (日-1,日+1):
                if 候 in 反查 and (2*日-和)*(2*候-和)>0:
                    结果.append((早,晚,反查[min(日,候)],反查[max(日,候)]))
    return 结果


def 首选(分组):
    最高 = len(next(iter(分组.values())))
    return [k for k,v in 分组.items() if len(v)==最高]


def 遮式选日(日期文件=材料/'测日.tsv'):
    候选 = list(历序(读测日(日期文件)))
    if len(候选) != 1:
        raise ValueError(f'月长可行解 {len(候选)} 组。需要唯一月序。')
    日序 = 候选[0][2]
    分组 = 按日配对(日序)
    return 日序, 分组, {k:邻日取法(日序,配对) for k,配对 in 分组.items()}


def 逐式(式,日序,影,商法):
    """输出差、法、原商、积刻和查疑。方向不合时不强取绝对值。"""
    早,晚,先,后 = 式
    实 = 影[早]-影[晚]
    法 = 影[后]-影[先] if 早 in (先,后) else 影[先]-影[后]
    if 法<=0 or not 0<实<法:
        理由 = '法为零或日影方向不合' if 法<=0 else '不合正商不足一日'
        return 实,法,None,None,理由
    原商 = 分(实*100, 法)
    积刻 = 50*(日序[早]+日序[晚]+1) - 取商(原商,商法)/2
    return 实,法,原商,积刻,''


def 自选试影(路径,商法):
    """只处理单组。最大的频数若并列就分列，不按所推时刻择优。"""
    记,序,影 = 读影(路径)
    if any(v<=0 for v in 影.values()):
        raise ValueError('影长必须为正')
    组 = 按日配对(序)
    for k in 首选(组):
        式列 = 邻日取法(序,组[k])
        yield 记,k,组[k],[(式,逐式(式,序,影,商法)) for 式 in 式列]


def 主程序():
    命令 = argparse.ArgumentParser(description=__doc__)
    命令.add_argument('--试影', type=Path, help='同台同器七列测影表，日序须连续计日')
    命令.add_argument('--商法', choices=['留余','截商','近商'], default='留余')
    参 = 命令.parse_args()
    if 参.试影 is None:
        日序,组,式列 = 遮式选日()
        print(f'{len(日序)}个测日，{sum(map(len,组.values()))}对。只读日期。')
        for k in 首选(组):
            print('两端日序和',k,'正午中点',分(k+1,2),'取对',len(组[k]),'邻日式',len(式列[k]))
            for 式 in 式列[k]:
                print(*式,sep='\t')
        return
    for 记,k,两端,结果 in 自选试影(参.试影,参.商法):
        print(*记,参.商法,'中点',分(k+1,2),'日，取对',len(两端),'候选',len(结果))
        print('实早\t实晚\t法早\t法晚\t实\t法\t原商\t日序\t日内刻\t报时或疑点')
        for 式,(实,法,商,积刻,疑) in 结果:
            if 疑:
                print(*式,实,法,'','','',疑,sep='\t')
            else:
                日,刻 = 报时(积刻)
                print(*式,实,法,商,日,积刻-100*日,刻,sep='\t')


if __name__ == '__main__':
    主程序()
