n=int(input())

inside={}
collect=0

for i in range(n):
    action,car,time=input().split()

    h=int(time[:2])
    m=int(time[3:])
    now = h * 60 + m
    if action=="IN":
        if car in inside:
            print(car, "ALREADY INSIDE")
        else:
            inside[car]=now
    else:
        if car not in inside:
            print(car, "NOT FOUND")
        else:
            stay =now - inside[car]
            fee =20
            if stay > 60:
                fee += (stay - 60 + 59) // 60 * 10
            print(car,"paid",fee,"for",stay, "min")
            collect+=fee
            del inside[car]
print("Still inside:", len(inside))
print("Collected:", collect)