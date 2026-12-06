n=int(input())
col=0
for _ in range(n):
    name,dt,dr=map(str,input().split())
    fine=0
    two,five=0,0
    if int(dr)>int(dt):
        d=int(dr)-int(dt)
        if d>14:
            due=d-14
            if due>7:
                five=due-7
                two=due-five
            else:
                two=due
        fine=two*2 + five*5
        col+=fine
        print(f"{name}: {d} days, fine {fine}")
    else:
        print(f"{name}: INVALID")
print("Collected: ",col)  