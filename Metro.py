b=int(input())
n=int(input())
done=0
block=0
spent=0
for i in range(1, n+1):
    a,b,hour=map(int, input().split())
    fare=10+abs(a-b)*2
    if 8<=hour<=10 or 17<=hour<=19:
        fare+=5
    if b>=fare:
        b-=fare
        spent+=fare
        done+=1
        print("Trip", str(i) + ":", fare, "| Balance", b)
    else:
        block+=1
        print("Trip", i, ":", "BLOCKED (need", fare, "have", b, ")")
print("Done", done, ", Blocked", block, ", Spent", spent)