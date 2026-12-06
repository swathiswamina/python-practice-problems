p=int(input())
n=int(input())
word=input().split()

used=[]
longest=word[0]
lost=False

for i in range(n):
    word2=word[i]
    small=word2.lower()
    player=i % p + 1

    reason=""

    if len(word2) < 3:
        reason="TOO SHORT"
    elif i > 0 and small[0] != previous[-1]:
        reason="WRONG START"
    elif small in used:
        reason = "REPEATED"

    if reason != "":
        print("Player", player, "loses at turn", str(i+1) + ":", reason)
        lost = True
        break

    used.append(small)
    previous = small

    if len(word2) > len(longest):
        longest = word2

if not lost:
    print("No one lost. Longest word:", longest)