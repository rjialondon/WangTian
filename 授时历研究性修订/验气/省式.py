"""枚举两式夹出第三式的正系数恒等式，再用单式反例证明不能再少。"""
from itertools import combinations, product
from math import comb as 组合数
from 验气 import 分, 材料, 读配对, 报时, 推至
from 六式 import 六项, 商法
from 选日 import 遮式选日
from 复算 import 要求, 写表


def 取式(扩展=False):
    式 = {str(i):e for i,e in enumerate(读配对(),1)}
    if 扩展:
        式.update(六项)
    return 式


def 原形(式, t):
    """各笔影长在 实−t×法 中的系数。相邻日在冬前取后减前，冬后取前减后。"""
    a,b,c,d = 式
    长,短 = (d,c) if a in (c,d) else (c,d)
    项 = {}
    for i,v in ((a,1),(b,-1),(长,-t),(短,t)):
        项[i] = 项.get(i,0)+v
    return 项


# 系数用常数与一次项成对保存，全在0<t<1上为正。
权 = {'1':(1,0),'t':(0,1),'1+t':(1,1),'1−t':(1,-1)}


def 寻夹式(式):
    """找 r(t) F丙 = p(t) F甲 + q(t) F乙。对每一个影长变量逐项核到二次。"""
    结果 = {}
    for i,j in combinations(式,2):
        笔 = set(式[i]) | set(式[j])
        if len(笔)!=4:  # 三笔式相交两笔，剩余非共用项必须在第三式出现
            continue
        for k in 式:
            if k in (i,j) or not set(式[k])<=笔:
                continue
            if not set(式[i]).symmetric_difference(式[j]).issubset(式[k]):
                continue
            项 = {n:[原形(式[n],t) for t in (0,1,2)] for n in (i,j,k)}
            def 加权(n,名):
                a,b = 权[名]
                return tuple((a+b*t)*项[n][t].get(号,0) for t in range(3) for 号 in sorted(笔))
            右 = {加权(k,名):名 for 名 in 权}
            for p,q in product(权,repeat=2):
                r = 右.get(tuple(a+b for a,b in zip(加权(i,p),加权(j,q))))
                if r is not None:
                    结果[i,j,k] = p,q,r
                    break
    return 结果


def 反例(扩展,撤=None):
    """从各组日变和目标比值反造28笔。按任意单位计算，仅用作数学反例。"""
    def 比(n):
        return 分(19,50) if n==撤 else 分(9,25)
    s = {73:91+比('1'),74:分(91),75:分(90),83:分(70),87:分(69),
         86:69-比('11')/比('10'),88:69-比('11'),
         89:50-1/比('12'),90:分(50),91:50+1/比('13'),92:分(49),
         93:40+比('14'),94:分(41),95:分(40),
         96:30+比('15'),97:分(30),98:分(29),99:28+比('16'),101:分(28)}
    # 令83、87影差为1，反解85与84。
    z = 比('戊')*(1+比('11'))/(1+比('戊'))
    s[85] = s[83]-z
    s[84] = s[85]+z/比('9')
    # 令77、81影差为1。先解76至82的相对形状，再由丙接到84。
    W = 1/比('7')
    X = (1+W)/(1+比('8'))
    A = X*比('8')
    Y = 1/比('5')
    C = (1+Y)*比('甲')/(1+比('甲')) if 扩展 else Y*比('2')
    V = 1+Y-C
    s[82] = s[84]+A/比('丙')
    s[81] = s[82]+W
    s[80] = s[81]+V
    s[79] = s[80]+C/比('3')
    s[77] = s[81]+1
    s[76] = s[77]-X
    s[78] = s[77]+Y
    return s


def 同刻验(扩展):
    序,组,候 = 遮式选日()
    式 = 取式(扩展)
    要求(set(取式(True).values())==set(候[137]),'日期枚举有变')
    夹 = 寻夹式(式)
    # 即便此处的恒等式搜索范围有限，仍需验证留下者各有一条独立的反例。
    须留 = [k for k in 式 if not any(k==z for x,y,z in 夹)]
    直达 = {k for x,y,k in 夹 if x in 须留 and y in 须留}
    要求(直达==set(式)-set(须留),'须留式尚不能直接覆盖余式')
    证例,逐算 = [],[]
    基准 = 反例(扩展)
    基序 = sorted(基准,key=基准.get)
    要求(len(set(基准.values()))==28,'基准有同影')
    for 撤 in [None]+须留:
        s = 反例(扩展,撤)
        要求(min(s.values())>0 and len(set(s.values()))==28 and sorted(s,key=s.get)==基序,'影序发生变化')
        for i,j in combinations(序,2):
            if (2*序[i]-137)*(2*序[j]-137)>0:
                要求((s[i]-s[j])*(abs(2*序[j]-137)-abs(2*序[i]-137))>0,'同侧不单调')
        编号 = 撤 or '对照'
        证例.append((len(式),编号,*(s[i] for i in sorted(序))))
        for 法 in 商法:
            列 = 推至(式.values(),序,s,法)
            for n,(实,日差,商,积刻) in zip(式,列):
                日,刻 = 报时(积刻)
                目标 = '戌初一刻' if n==撤 else '戌初二刻'
                要求((日,刻)==(68,目标),f'反例不成立，{编号} {n} {法} {商} {刻}')
                逐算.append((len(式),编号,法,n,实,日差,商,积刻-6800,刻))
    return 须留,夹,证例,逐算


def 排序边(序,式):
    """只使用同侧单调和单式的 0<实<法。仅作大小传递。"""
    同侧 = {(i,j) for i in 序 for j in 序 if (2*序[i]-137)*(2*序[j]-137)>0
             and abs(2*序[i]-137)<abs(2*序[j]-137)}
    各式 = {}
    for n,(a,b,c,d) in 式.items():
        长,短 = (d,c) if a in (c,d) else (c,d)
        边 = {(a,b),(长,短)}
        if a==长:
            边.add((b,短))
        if b==短:
            边.add((长,a))
        各式[n] = 边
    return 同侧,各式


def 传递(序,边):
    邻 = {i:set() for i in 序}
    for i,j in 边:
        邻[i].add(j)
    for k in 序:
        for i in 序:
            if k in 邻[i]:
                邻[i] |= 邻[k]
    要求(not any(i in 邻[i] for i in 序),'有循环')
    return {(i,j) for i in 序 for j in 邻[i]}


def 最小排法(用商=True):
    """查遍原16式的所有子集。先封闭最小候选，再由包含关系遍历超集。"""
    序 = 遮式选日()[0]
    式 = 取式()
    同侧,各式 = 排序边(序,式)
    全边 = 传递(序,同侧.union(*各式.values()))
    要求(len(全边)==375,'完整影序改变')
    方案,统计 = [],[]
    for 数 in range(17):
        成=0
        for 子 in combinations(式,数):
            留 = set(子)
            if any(最小<=留 for 最小 in 方案):
                成+=1
                continue
            # 必须满足反例揭示的必要条件。再核充分条件。
            if not 符合下界(留):
                continue
            if 用商 and {'7','8'}<=留:
                留.add('4')  # 夹商恒等式
            边 = 同侧.union(*(各式[n] for n in 留))
            if 用商 and {'4','7'}<=留:
                边.add((76,82))  # 同刻区间给出 1+1/q7-1/q4>0，不假设原8也同刻
            if 传递(序,边)==全边:
                方案.append(set(子))
                成+=1
        统计.append((数,成))
    return 方案,统计,全边


单项 = ('1','3','9','10','12','14','15','16')
双项 = {'2','6'}
三项 = {'4','7','8'}


def 符合下界(留):
    return set(单项)<=留 and bool(留 & 双项) and len(留 & 三项)>=2


def 排序反例():
    """目标关系逐一反转。撤去的式不再施加任何商或方向条件。"""
    基 = 反例(False)
    m = 分(9,25)
    for n,i,值,较 in [
        ('1',73,'90.5',(73,74)),('3',79,'79.5',(79,78)),('9',84,'69.9',(84,83)),
        ('10',86,'68.8',(88,86)),('12',89,'49.5',(92,89)),('14',94,'40.2',(94,93)),
        ('15',96,'29.8',(96,97)),('16',99,'27.9',(99,101))]:
        yield {n},{**基,i:分(值)},较
    s = 基.copy()
    s[80]=(s[77]+s[81])/2
    s[79]=s[80]+(s[78]-s[80])/m
    yield 双项,s,(80,77)
    for 撤,X,W,较 in [
        ({'4','7'},分(9,10),(1+m)*分(9,10)-1,(81,76)),
        ({'4','8'},4,1/m,(76,82)),
        ({'7','8'},1/m,1,(76,82))]:
        s=基.copy()
        s.update({77:80,81:79,78:80+1/m,80:79+1/m,79:79+2/m,76:80-X,82:79-W})
        yield 撤,{i:分(v) for i,v in s.items()},较


def 余三对(处,序,同侧,目标):
    """连十六个完整商都固定为36刻，展示余三对的全部长、等、短组合。"""
    未定=[(i,j) for i,j in combinations(sorted(序),2) if (i,j) not in 目标 and (j,i) not in 目标]
    要求(未定==[(85,87),(89,94),(95,96)],'未定影对有变')
    行=[]
    q=分(9,25)
    for 扩 in (False,True):
        式=取式(扩)
        for a,b,c in product((1,) if 扩 else (-1,0,1),(-1,0,1),(-1,0,1)):
            s=反例(扩)
            if not 扩:
                s[85]=s[87]+a*q/2
                s[84]=s[85]+(s[83]-s[85])/q
            s[94]=s[89]-b
            s[93]=s[95]+q*(s[94]-s[95])
            s[96]=s[95]-c*q/2
            s[97]=s[96]-q
            s[98]=s[97]-1
            s[99]=s[101]+q*(s[98]-s[101])
            要求(all(s[i]>s[j] for i,j in 同侧|目标),'未定对干扰已定关系')
            要求(all(商==36 for _,_,商,_ in 推至(式.values(),序,s)),'原商有变')
            态=tuple('短等长'[1+(s[i]>s[j])-(s[i]<s[j])] for i,j in 未定)
            行.append((len(式),*态,*(s[n] for n in sorted(s))))
    要求(len({r[:4] for r in 行})==36,'余三对未覆盖')
    写表(处/'影序未定.tsv','范围 85比87 89比94 95比96 '+' '.join(map(str,sorted(序))),行)
    print('各商固定36刻，原16式余三对可排27种。增至22式余两对可排9种。')


def 查排序(处):
    序=遮式选日()[0]
    式=取式()
    同侧,各式=排序边(序,式)
    方案,统计,目标=最小排法()
    余三对(处,序,同侧,目标)
    表=[]
    for 撤,s,(i,j) in 排序反例():
        要求(all(s[a]>s[b] for a,b in 同侧) and min(s.values())>0,'排序例不同侧')
        要求((i,j) in 目标 and s[i]<s[j],'未反转')
        for f in 商法:
            核=推至([e for n,e in 式.items() if n not in 撤],序,s,f)
            要求(all(q==36 and t==6882 for _,_,q,t in 核),'余式必须精确同商')
        表.append(('、'.join(sorted(撤,key=int)),i,j,*(s[n] for n in sorted(s))))
    def 串(选):
        return '、'.join(sorted(选,key=int))
    要求(len(表)==12,'反例不齐')
    写表(处/'反转影序.tsv','撤式 原应长 原应短 '+' '.join(map(str,sorted(序))),表)
    简,计,_=最小排法(False)
    要求(len(方案)==6 and len(简)==2 and {len(x) for x in 方案+简}=={11},'最小排法有变')
    写表(处/'影序最少式.tsv','条件 所留原式',
         [('仅大小传递',串(s)) for s in 简]+[('同刻区间',串(s)) for s in 方案])
    写表(处/'子集计数.tsv','保留式数 全部子集 仅传递得375 用商得375 保原16同刻',
         [(n,组合数(16,n),计[n][1],统计[n][1],组合数(2,n-14) if n>=14 else 0) for n in range(17)])
    print('排375对，大小传递最少11式、2种。用商最少11式、6种。12组翻序反例均核同。')


# 同一组四个原商依次为 P/L、Q/R、Q/L、P/R。P+L = Q+R。
四商 = [('8','7','4','乙'),('甲','5','6','2'),('戊','11','己','丁')]


def 补两商(组,已知,所需=None):
    """用两个完整的原商补同一组的另外两个。只适用于此处的0<q<1。"""
    值={i:分(已知[n]) for i,n in enumerate(组) if n in 已知}
    要求(len(值)==2 and all(0<q<1 for q in 值.values()),'每组需输入两个未经取整的正日商，均小于一')
    i,j=值
    a,b=值[i],值[j]
    比={
        (0,1):lambda:(1+a)/(1+b),
        (0,2):lambda:1+a-b,
        (0,3):lambda:a/b,
        (1,2):lambda:b/a,
        (1,3):lambda:1/(1+a-b),
        (2,3):lambda:(1-a)/(1-b)
    }[i,j]()
    p = 值[0] if 0 in 值 else 值[3]*比 if 3 in 值 else 比*(1+值[1])-1
    u = 1+p-比
    结果 = {n:q for n,q in zip(组,(p,u/比,u,p/比)) if 所需 is None or n in 所需}
    要求(all(0<q<1 for q in 结果.values()),'补出的日商已超出适用范围')
    return 结果


def 补全原商(已知,扩展=False):
    """所留式号映到未取整的日商。只检查所选范围，候选越界不影响原书组。"""
    式=取式(扩展)
    得={n:分(q) for n,q in 已知.items()}
    要求(得.keys()<=式.keys() and all(0<q<1 for q in 得.values()),'请核编号或日商')
    for 组 in 四商:
        范围=[n for n in 组 if n in 式]
        if len(范围)<2:
            continue
        取=[n for n in 范围 if n in 得]
        要求(len(取)>=2,'同组不足两个完整商')
        补=补两商(组,{n:得[n] for n in 取[:2]},范围)
        要求(all(补[n]==得[n] for n in 取),'所给完整商彼此不合')
        得.update(补)
    要求(得.keys()==式.keys(),'尚缺无法从别式推出的商')
    return {n:得[n] for n in 式}


def 求秩(式,t):
    """以固定商t在28个影长上的约束求秩，给出完整商最少数的下界。"""
    基={}
    for e in 式.values():
        行={i:分(v) for i,v in 原形(e,t).items() if v}
        while 行:
            j=min(行)
            if j not in 基:
                基[j]={k:v/行[j] for k,v in 行.items()}
                break
            倍=行[j]
            for k,v in 基[j].items():
                行[k]=行.get(k,0)-倍*v
                if not 行[k]:
                    del 行[k]
    return len(基)


def 精商最小(扩):
    式=取式(扩)
    分组=[[n for n in 组 if n in 式] for 组 in 四商]
    可选=[g for g in 分组 if len(g)>1]
    固定=set(式)-set().union(*可选)
    最小数=求秩(式,分(9,25))
    方案=[]
    for 取 in product(*(combinations(g,2) for g in 可选)):
        选=固定.union(*取)
        要求(len(选)==最小数,'构造未达到秩下界')
        方案.append([n for n in 式 if n in 选])
    return 方案


def 核精商(处):
    行=[]
    for 扩 in (False,True):
        式=取式(扩)
        方案=精商最小(扩)
        要求(len(方案)==(216 if 扩 else 9),'完整商方案数异常')
        print(f'{len(式)}式保完整商，最少{len(方案[0])}式，{len(方案)}种选法')
        for i,选 in enumerate(方案,1):
            行.append((len(式),i,len(选),'、'.join(选)))
    写表(处/'完整商最少式.tsv','范围 方案号 最少数 所留编号',行)


# 报戌初二刻所容许的原日商。区间端点按同一个商法使用。
报刻界={
    '留余':(分(107,300),分(113,300),False,True),
    '截商':(分(36,100),分(38,100),True,False),
    '近商':(分(71,200),分(75,200),True,False),
}


def 丁丑己丑影差比(原十一,候戊):
    """(S85−S87)/(S83−S88)，两组日差共用同一个分母。"""
    return 1/(1+候戊)-原十一/(1+原十一)


def 查界(处):
    from 验气 import 合成影
    序=遮式选日()[0]
    式=取式(True)
    表=[]
    步=分(1,10**9)
    for 法,(左,右,含左,含右) in 报刻界.items():
        下=丁丑己丑影差比(右,右)
        上=丁丑己丑影差比(左,左)
        for 端,值,闭 in [('左',左,含左),('右',右,含右)]:
            for 方向 in (-1,0,1):
                t=值+方向*步
                s=合成影(序,69,t*100)
                比=(s[85]-s[87])/(s[83]-s[88])
                要求(比==丁丑己丑影差比(t,t),'影差比有变')
                在内=闭 if not 方向 else (方向==1)==(端=='左')
                for _,_,商,刻 in 推至(式.values(),序,s,法):
                    要求(商==100*t and (报时(刻)==(68,'戌初二刻'))==在内,'边界取舍不符')
        表.append((法,左,右,int(含左),int(含右),下,上,int(含右),int(含左)))
    写表(处/'丁丑己丑影差界.tsv','商法 日商下界 日商上界 含下 含上 影差比下界 影差比上界 比含下 比含上',表)
    print('原11与候戊同刻的条件影差界，三法共18组端点及邻域核同。')


def 出表(处):
    处.mkdir(exist_ok=True,parents=True)
    关系表,影表,逐行,总表=[],[],[],[]
    for 扩 in (False,True):
        须留,夹,例,算=同刻验(扩)
        数=len(取式(扩))
        关系表.extend((数,*三式,*权值) for 三式,权值 in 夹.items())
        影表.extend(例)
        逐行.extend(算)
        总表.append((数,len(须留),'、'.join(须留),'、'.join(k for k in 取式(扩) if k not in 须留)))
        print(f'{数}式保同刻，唯一最少 {len(须留)} 式，逐式反例 {len(例)-1} 组')
    号=sorted(遮式选日()[0])
    写表(处/'同刻最少式.tsv','范围 最少数 必留 可推出',总表)
    写表(处/'夹商恒等式.tsv','范围 前提一 前提二 推得 一权 二权 结果权',关系表)
    写表(处/'单式偏刻影.tsv','范围 目标 '+' '.join(map(str,号)),影表)
    写表(处/'单式偏刻核.tsv','范围 目标 商法 所验式 实 法 商刻 日内刻 报刻',逐行)
    查排序(处)
    核精商(处)
    查界(处)


if __name__=='__main__':
    出表(材料.parent/'验算')
