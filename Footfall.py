
n = int(input())
a = list(map(int, input().split()))
count = 1
maxc = 1
start = 1
maxs= 1

for i in range(1, n):
    if a[i] > a[i - 1]:
        count = count + 1
    else:
        count = 1
        start = i + 1
    if count > maxc:
        maxc = count
        maxs = start
print(maxc, maxs)
