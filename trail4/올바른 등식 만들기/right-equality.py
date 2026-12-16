n, m = map(int, input().split())
nums = list(map(int, input().split()))

# dp[i][j] = i개의 숫자를 사용하여
# 실제 결과 j-20을 만드는 경우의 수

dp = [[0] * 41 for _ in range(n+1)]
dp[0][20] = 1

for i in range(n):
    for j in range(41):

        if dp[i][j] == 0:
            continue

        val = nums[i]

        # 덧셈
        p_result = j + val

        if 0 <= p_result <= 40:
            dp[i+1][p_result] += dp[i][j]

        # 뺄셈
        m_result = j - val

        if 0 <= m_result <= 40:
            dp[i+1][m_result] += dp[i][j]


print(dp[n][m+20])