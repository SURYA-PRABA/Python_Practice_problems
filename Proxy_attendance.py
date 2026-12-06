n=int(input())
l=list(map(int,input().split()))
ab=[]
p=n-len(set(l))
for j in l:
    if j>n or j<=0:
        p+=1
for i in range(1,n+1):
    if i not in l:
        ab.append(i)
if len(ab)>0:
    print("Absent:",*ab)
else:
    print("Absent: none")
print("Proxy:",p)
