n=int(input())
high=0
for _ in range(n):
    studmark=list(map(str,input().split()))
    s,c,low=0,0,0
    for m in range(1,len(studmark)):
        s+=int(studmark[m])
        if int(studmark[m])<35:
            c+=1
            if c==1:
                low=m
    result="FAIL"
    if c==0:
        result="PASS"
        print(f"{studmark[0]}: Total {s}, {result}")
    elif c==1 and int(studmark[low])>=30:
        result="PASS"
        g=int(studmark[low])+(35-int(studmark[low]))
        s=s+g-int(studmark[low])
        print(f"{studmark[0]}: Total {s}, {result} (Grace)")        
    else:
        print(f"{studmark[0]}: Total {s}, {result}")
    if s>high and result=="PASS":
        high=s
        name=studmark[0]
print("Topper: ",name)