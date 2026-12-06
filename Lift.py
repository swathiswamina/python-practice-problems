cap = int(input())
n = int(input())
a = list(map(int, input().split()))

total = 0
count = 0

for w in a:
    if total + w <= cap:
        total += w
        count += 1
    else:
        break

if count == n:
    print("ALL IN", total)
else:
    print(count, total, "WAITING", n-count)