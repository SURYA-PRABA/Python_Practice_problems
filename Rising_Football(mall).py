hs=int(input())
v=list(map(int,input().split()))
maxi=1
start=1
for i in range(len(v)):
    temp=[v[i]]
    for j in range(i,len(v)-1):
        if v[j+1]>v[j]:
            temp.append(v[j+1])
            if len(temp)>maxi:
                maxi=len(temp)
                start=i+1          
        else:
            temp=[]         
print(maxi,start)  