# Spreadsheet-style 0.5 s deterministic balance check, without game rendering or engine.
lengths=[[8,10,12,8,8,8],[12,12,12,12,8,8]]
routes=[{'a':[1,2,3,4,5,6]},{'a':[1,2,5,6],'b':[3,4,5,6]}]
areas=[dict(A=[1,2],B=[2,3],C=[3],D=[4,5],E=[5,6],F=[2,3],G=[3,4]),
       dict(H=[1,2],I=[3,4],J=[2,4],K=[5,6],L=[6],M=[2,5],N=[4,5])]
costs=dict(r=80,s=100,p=100,m=70)
# dmg, cd, same interval cap, slow beats, ignore armor
pigs={'r':(12,1,1,0,0),'ra':(18,1,1,0,0),'rb':(13,1,1,0,1),
's':(54,4,1,0,0),'sa':(92,4,1,0,0),'sb':(54,3,1,0,1),
'p':(24,3,3,0,0),'pa':(35,3,3,0,0),'pb':(24,3,5,0,0),
'm':(9,2,1,2,1),'ma':(9,2,2,2,1),'mb':(21,2,1,4,1)}
# courage, m per sec, armor, breach
humans={'f':(80,2,0,1),'x':(62,4,0,1),'j':(138,2,8,1),'c':(250,2,3,2),'b':(690,2,5,6)}
income=[[200,60,80,90,100,110],[240,80,90,100,110,120]]
# groups: route,kind,count,delay,spawn_separation; times are seconds
waves=[
['af6:0:2','af6:0:1.5 ax5:8:1','aj4:0:3 af6:3:1','af10:0:1 ac2:5:5 ax6:12:1','aj6:0:2 ax10:4:1 ac3:9:4','aj5:0:2 ab1:7:0 af12:9:1 ax8:15:1'],
['af5:0:2 bf5:5:2','ax7:0:1 bf7:0:1.5','aj4:0:2 bf9:0:1 bx5:9:1','ac3:0:4 bj5:0:2 ax7:8:1 bx7:8:1','af12:0:1 bf12:0:1 ac3:9:3 bj5:10:1.5','aj6:0:2 bc4:0:3 ab1:9:0 bf12:7:1 ax10:13:1 bx10:13:1']]
def groups(st):
    for g in st.split():
        h,s,d=g.split(':')
        yield h[0],h[1],int(h[2:]),int(float(s)*2),int(float(d)*2)
def test(m,w,board,hatch=False,verbose=False,spec=None):
    if isinstance(board,str): board={s[0]:s[1:] for s in board.split()}
    cover=areas[m].copy()
    if hatch:
        assert m==0 and 'F' not in board
        cover['D']=[2,4,5]
    queue=[]
    for r,h,n,st,ds in groups(spec or waves[m][w]):
        segs=routes[m][r]
        for j in range(n): queue.append((st+j*ds,len(queue),h,segs))
    queue.sort()
    cool={k:0 for k in board}
    t=0; alive=[]; loss=0; leaks='';stats={k:0 for k in board}
    while (queue or alive) and loss<6:
        while queue and queue[0][0]==t:
            _,uid,h,seg=queue.pop(0)
            hp,v,a,damage=humans[h]
            alive.append(dict(h=h,i=uid,rem=sum(lengths[m][s-1] for s in seg),hp=hp,v=v/2,arm=a,dmg=damage,slow=0,segs=seg.copy(),left=lengths[m][seg[0]-1]))
        alive.sort(key=lambda e:(e['rem'],e['i']))
        for k,b in sorted(board.items()):
            if cool[k]>t:continue
            targets=[e for e in alive if e['segs'][0] in cover[k]]
            if not targets:continue
            dmg,cd,cap,slow,pierce=pigs[b]
            cool[k]=t+cd
            for e in [q for q in targets if q['segs'][0]==targets[0]['segs'][0]][:cap]:
                hit=max(1,dmg-(0 if pierce else e['arm']))
                e['hp']-=hit
                stats[k]+=min(hit,hit+e['hp'])
                if e['hp']<=0:alive.remove(e)
                else:e['slow']=max(e['slow'],t+slow)
        for e in alive.copy():
            inc=e['v']*(.5 if e['slow']>t else 1)
            e['rem']-=inc
            e['left']-=inc
            if e['rem']<=0:
                loss+=e['dmg'];leaks+=e['h'];alive.remove(e)
            elif e['left']<=0:
                e['segs'].pop(0);e['left']+=lengths[m][e['segs'][0]-1]
        t+=1
        assert t<500
    if verbose:print(stats)
    return loss,t/2,leaks
def total(m,board):
    return sum(costs[k[1]]+(70 if len(k)>2 else 0)+(40 if k[0] in 'GMN' else 0) for k in board.split())
def play(m,boards,hatch,verbose=False):
    for i,b in enumerate(boards):
        print(i+1,b,total(m,b),sum(income[m][:i+1]),test(m,i,b,hatch,verbose))
if __name__=='__main__':
    for m in range(2):
        play(m,(['Ar Ds','Ar Ds','Ar Ds Bp','Ar Ds Bp Er','Ar Ds Bpa Er Am'.replace('Am','Cm'),'Ar Dsa Bpa Er Cm Gr'] if m==0 else ['Hr Ir Lr','Hr Ir Lr Js','Hr Ir Lr Js Kp','Hr Ir Lr Js Kpa','Hra Ir Lr Jsa Kpa','Hra Ira Lr Jsa Kpa Mm']),m==0)
