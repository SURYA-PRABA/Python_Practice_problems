balls=list(map(str,input().split()))
over=6
wicket=0
totalrun=0
overrun=0
o=1
bc=0
for i in balls:
    if i=='W':
        wicket+=1
        over-=1
        bc+=1
    elif i=='Wd':
        overrun+=1
        totalrun+=1
    elif i=='Nb':
        overrun+=1
        totalrun+=1
    else:
        overrun+=int(i)
        totalrun+=int(i)
        over-=1
        bc+=1
    if over==0:
        print(f"Over {o}: {overrun} runs, Score {totalrun}/{wicket}")
        over=6
        overrun=0
        bc=0
        o+=1
if bc>0:
    print(f"Over {o} ({bc} balls): {overrun} runs, Score {totalrun}/{wicket}")