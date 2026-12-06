n = int(input())
topper=""
high=-1
for i in range(n):
    data= input().split()
    name= data[0]
    m= list(map(int, data[1:]))

    failed = 0
    pos = -1

    for j in range(5):
        if m[j] < 35:
            failed += 1
            pos = j

    grace = False

    if failed == 1 and m[pos] >= 30:
        m[pos] =35
        grace= True

    total = sum(m)

    if failed == 0:
        result ="PASS"
    elif grace:
        result ="PASS (Grace)"
    else:
        result="FAIL"

    print(name+":","Total", total, ",", result)

    if result != "FAIL" and total > high:
        high=total
        topper= name

if topper=="":
    print("Topper: none")
else:
    print("Topper:", topper)