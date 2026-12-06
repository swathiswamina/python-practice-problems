n=int(input())
a=input().split()
best=[]
max=0
for i in range(n):
    temp=[]
    for j in range(i, n):
        if a[j].lower() in [x.lower() for x in temp]:
            break
        temp.append(a[j])
    if len(temp)>max:
        max=len(temp)
        best=temp
print(max)
print(*best)