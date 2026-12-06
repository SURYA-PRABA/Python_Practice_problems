n=int(input())
songs=list(map(str,input().split()))

m=0
playlist=[]

for i in range(n):
    temp=[]
    for j in range(i,n):
        if songs[j].lower() in [x.lower() for x in temp]:
            break
        temp.append(songs[j])
    if len(temp)>m:
        m=len(temp)
        playlist=temp.copy()

print(m)
print(*playlist)