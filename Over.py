a=input().split()

total=0
w=0
runs=0
balls=0
over=1

for x in a:
    if x=="Wd" or x=="Nb":
        runs+=1
        total+=1

    elif x=="W":
        w+=1
        balls+=1

    else:
        runs+=int(x)
        total+=int(x)
        balls+=1

    if balls==6:
        print("Over", str(over) + ":",runs,"runs, Score", str(total) + "/" + str(w))

        over+= 1
        runs=0
        balls=0

if balls>0 or runs>0:
    print("Over", over, "(" + str(balls),"balls):", runs, "runs, Score",str(total) + "/" + str(w))