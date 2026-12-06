
s = input()
count = 0
maxc = 0
start = 0
maxs = 0
for i in range(len(s)):
    if s[i] == '0':
        if count == 0:
            start = i + 1
        count = count + 1
        if count > maxc:
            maxc = count
            maxs = start
    else:
        count = 0
if maxc == 0:
    print("ALL LIT")
else:
    print(maxc, maxs)
