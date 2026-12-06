n=int(input())
s=str(n)
st=list(s)
c=0
long=[]
ind=[]
for i in range(len(st)):
    if st[i]=='0':
        c+=1
        if c==1:
            ind.append(i+1)
    else:
        if c>0:
            long.append(c)
            c=0
if '0' in st:
    if len(long)==0:
        print(1,1)
    else:
        print(max(long),ind[long.index(max(long))])
else:
    print("ALL LIT")