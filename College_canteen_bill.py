food=list(map(str,input().split()))
d={}
menu="TCSVP"
for i in food:
    if i not in d:
        d[i]=1
    else:
        d[i]+=1
t,c,s,v,p=0,0,0,0,0
if 'T' in d:
    t=d['T']*10
    print(f"Tea x {d['T']} = {t}")
if 'C' in d:
    c=d['C']*15
    print(f"Coffee x {d['C']} = {c}")
if 'S' in d:
    s=d['S']*12
    print(f"Samosa x {d['S']} = {s}")
if 'V' in d:
    v=d['V']*8
    print(f"Vada x {d['V']} = {v}")
if 'P' in d:
    p=d['P']*20
    print(f"Puff x {d['P']} = {p}")
inv=0
for fd in food :
    if fd not in menu:
        inv+=1
print("Invalid codes:",inv)
print("Total:",t+c+s+v+p)