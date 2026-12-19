from check import *
waves[1][2:]=['aj3:0:3 bf6:0:1.5 bx3:10:1','ac2:0:6 bj4:0:3 ax5:7:1 bx5:11:1','af9:0:1 bf9:0:1 ac2:11:4 bj3:11:2','aj4:0:3 bc2:0:5 ab1:16:0 bf8:6:1 ax6:11:1 bx4:15:1']
income[0]=[200,60,100,90,100,110]
income[1]=[240,90,100,110,120,140]
def trial(m,bs,opening=False):
    for b in bs.split(','):
        print(b,total(m,b),[test(m,i,b,opening)[0] for i in range(6)])
