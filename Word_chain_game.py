p=int(input())
n=int(input())
words=list(map(str,input().split()))
l=[]
for i in words:
    l.append(len(i))
c=1
k=1
end=words[0][l[0]-1]
uni=[]
for j in range(1,n):
    c+=1
    if len(words[j])==2:
        print(f"Player {c} loses at turn {j+1}: TOO SHORT")
        break      
    if words[j].startswith(end)==False:
        print(f"Player {c} loses at turn {j+1}: WRONG START")
        break
    if words[j] not in uni:
        uni.append(words[j])
    else:
        print(f"Player {c} loses at turn {j+1}: REPEATED")
        break
        
    end=words[j][l[k]-1]
    k+=1
    if c==p:
        c=0
else:
    print("No one lost. Longest word:",words[l.index(max(l))])