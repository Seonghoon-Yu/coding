n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

answer = -float('inf')

for top in range(n):

    arr = [0] * n

    for bottom in range(top, n):

        # 1. 현재 행을 열별로 더하기
        for c in range(n):
            arr[c] += grid[bottom][c]

        # 2. 최대 연속 부분 합 DP
        dp = [0] * n
        dp[0] = arr[0]

        for i in range(1, n):
            dp[i] = max(arr[i], dp[i-1] + arr[i])

        # 3. 정답 갱신
        answer = max(answer, max(dp))

print(answer)