s=input()
uni=set(s)
k=len(uni)
mini=len(s)
short=""
start=0
for i in range(len(s)):
    for j in range(i,len(s)):
        shop=s[i:j+1]
        if len(set(shop))==k:
            if len(shop)<mini:
                mini=len(shop)
                short=shop
                start=i+1
            break
print(mini,start)
print(short)
        