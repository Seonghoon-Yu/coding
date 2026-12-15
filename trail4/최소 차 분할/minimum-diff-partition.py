n = int(input())
arr = list(map(int, input().split()))

total = sum(arr)

dp = [False] * (total+1)
dp[0] = True

for a in arr:
    for i in range(total, a-1,-1):
        if dp[i-a]:
            dp[i] = True


answer = float('inf')
for i in range(total):
    if dp[i]:
        a = total-i
        b = i
        answer = min(abs(a-b), answer)

print(answer)