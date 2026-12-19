from balance import *
waves[1][3]='ac2:0:6 bj4:0:3 ax5:7:1 bx4:11:1'
humans['b']=(540,2,5,6)
plans=[(0,True,'Ar Ds,Ar Ds Er,Ar Ds Er Bp,Ar Ds Er Bpa,Ar Dsa Er Bpa,Ar Dsa Er Bpa Gm'),
 (0,False,'As Dr,As Dr Er,As Dr Er Bp,As Dr Er Bpa,As Dr Er Bpa Fs,As Dr Er Bpa Fsa'),
 (1,False,'Jp Kp,Jp Kp Ls,Jp Kp Ls Hs,Jp Kp Ls Hs Is,Jp Kpa Ls Hs Is,Jp Kpa Ls Hs Is Mpa')]
if __name__=='__main__':
    for m,h,order in plans:
        play(m,order.split(','),h)
    for m in range(2):print([sum(k[2] for k in groups(w)) for w in waves[m]])
