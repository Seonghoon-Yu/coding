n = int(input())
x1, x2 = [], []
for _ in range(n):
    a, b = map(int, input().split())
    x1.append(a)
    x2.append(b)

# Please write your code here.
## 겹치지 않게 가장 많은 수의 선분.


lines = [(x, y) for x, y in zip(x1,x2)]
lines.sort()



dp = [1] * n

for i in range(n):
    for j in range(i):
        if lines[i][0] > lines[j][1]:
            dp[i] = max(dp[j]+1, dp[i])

print(max(dp))