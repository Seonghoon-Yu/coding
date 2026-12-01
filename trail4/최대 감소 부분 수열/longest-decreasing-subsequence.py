n = int(input())
m = list(map(int, input().split()))

# Please write your code here.


dp = [1] * n

for i in range(n):
    for j in range(i):
        if m[i] < m[j]:
            dp[i] = max(dp[i], dp[j]+1)

answer = 0
for d in dp:
    answer = max(d, answer)
print(answer)