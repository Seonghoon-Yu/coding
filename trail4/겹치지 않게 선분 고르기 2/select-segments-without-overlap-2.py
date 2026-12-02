n = int(input())
x1, x2 = [], []
for _ in range(n):
    a, b = map(int, input().split())
    x1.append(a)
    x2.append(b)

# Please write your code here.

lines = []
for x, y in zip(x1, x2):
    lines.append((x,y))

lines.sort()


## dp 배열 정의
# 해당 선분이 고르기 전까지의 선분 수
# 못고름
dp = [1] * len(lines)
# dp[0] = 1 # 첫번쨰 가장 짧은건 고름


for i in range(n):
    cur_x, cur_y = lines[i]
    for j in range(i):
        prev_x, prev_y = lines[j]
        # if dp[j] == -1:
        #     continue
        if prev_y < cur_x:
            dp[i] = max(dp[i], dp[j]+1)

print(max(dp))



