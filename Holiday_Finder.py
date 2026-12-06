date=input()
month=[31,28,31,30,31,30,31,31,30,31,30,31]
days=["Thrusday","Friday","Saturday","Sunday","Monday","Tuesday","Wednesday"]
d,m=map(int,date.split("/"))
t=0
for i in range(m-1):
    t+=month[i]
total=t+d
w=days[(total-1)%7]
if w=="Saturday" or w=="Sunday":
    week="Holiday"
else:
    week="Working"
if d<=month[m-1]:
    print(w,"Day",total,week)
else:
    print("Invalid Date")