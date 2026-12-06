n=int(input())

for i in range(n):
    num=int(input())
    temp=num
    c=0

    while(1):
        temp=(temp+1)%1000000
        c+=1
        rev=0
        t=temp
        while t!=0:
            d=t%10
            rev=rev*10+d
            t//=10
        if temp==rev:
            print("%06d"%temp,c)
            break
