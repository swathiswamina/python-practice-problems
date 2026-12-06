
a = input().upper().split()
l = ["Tea", "Coffee", "Samosa", "Vada", "Puff"]
code= ["T", "C", "S", "V", "P"]
price= [10, 15, 12, 8, 20]
count= [0, 0, 0, 0, 0]
invalid = 0
total = 0

for i in range(len(a)):
    found = 0
    for j in range(5):
        if a[i] == code[j]:
            count[j] = count[j] + 1
            found = 1
            break
    if found == 0:
        invalid+=1
for i in range(5):
    if count[i] > 0:
        
        amount = count[i] *price[i]
        print(l[i], "x", count[i], "=", amount)
        total+= amount
print("Invalid codes:", invalid)
print("Total:", total)
