n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

INF = float('inf')
dp = [[-INF] * m for _ in range(n)]
dp[0][0] = 1

'''
점프한 이후 칸에 적혀져 있는 수가 더 커야함.
점프는 오른쪽 왼쪽
'''
for r in range(n):
    for c in range(m):
        for x in range(r):
            for y in range(c):
                if x == r and y == c:
                    continue

                if dp[x][y] != -INF:
                    if grid[r][c] > grid[x][y]:
                        dp[r][c] = max(dp[r][c], dp[x][y]+1) 

answer = 0
# print(dp)
for d in dp:
    answer = max(max(d), answer)
print(answer)