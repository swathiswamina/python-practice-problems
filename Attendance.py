
n=int(input())
a=list(map(int, input().split()))
l =[]
proxy= 0
for i in range(n):
    l.append(0)
for i in range(len(a)):
    if a[i] < 1 or a[i] > n:
        proxy+= 1
    elif l[a[i] - 1] == 1:
        proxy+=1
    else:
        l[a[i]-1]= 1
l2= []
for i in range(n):
    if l[i]==0:
        l2.append(i+1)
if len(l2) == 0:
    print("Absent: none")
else:
    print("Absent:", l2)

print("Proxy:", proxy)
