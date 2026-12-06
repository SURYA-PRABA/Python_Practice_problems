lwt=int(input())
n=int(input())
nwt=list(map(int,input().split()))
total=sum(nwt)
if total<=lwt:
    print("ALL IN",total)
else:
    i=n-1
    c=0
    while i>=0:
        total-=nwt[i]
        c+=1
        if total<lwt:
            print(n-c,total,"WAITING",c)
            break
        i-=1