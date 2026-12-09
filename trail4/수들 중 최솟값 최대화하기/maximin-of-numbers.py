n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.
# N x N인 이차원 격자 내 각 칸에 정수값이 적혀 있습니다.
# 정확히 N개의 칸에 색칠을 하여 각 행과 열에 정확히 1개의 색칠된 칸만 오도록 하려고 합니다.
# 이러한 조건 하에서 색칠된 칸에 적힌 수들 중 최솟값이 최대가 되도록 하느 프로그램.

# N x N인 이차원 격나 내
# 정확히 N개의 칸에 색칠
# 각 행과 열에 정확히 1개의 색칠된 칸만 오도록 하려고 함.
# 조건 하에서 색칠된 칸에 적힌 수들 중 최솟값이 최대.

answer = 0
visited = [False] * n
def dfs(r, selected):
    global answer

    if len(selected) == n:
        nums = []
        for r, c in selected:
            nums.append(grid[r][c])
        
        min_num = min(nums)
        answer = max(min_num, answer)
        return
    

    for c in range(n):
        if visited[c]:
            continue

        visited[c] = True
        selected.append((r, c))


        dfs(r+1, selected)

        visited[c] = False
        selected.pop()


dfs(0, [])

print(answer)