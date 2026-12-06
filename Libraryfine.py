
n=int(input())
total=0
for i in range(n):
    name,daytook,dayr =input().split()
    daytook = int(daytook)
    dayr = int(dayr)
    if dayr < daytook:
        print(name+": INVALID")
    else:
        days= dayr - daytook
        fine= 0
        if days<= 14:
            fine = 0
        elif days<= 21:
            fine = (days - 14) * 2
        else:
            fine = (7 * 2) + (days - 21) * 5
        if fine > 100:
            fine = 100
        print(name + ":", days, "days, fine", fine)
        total = total + fine

print("Collected:", total)
