n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

# 색칠, 합 최댓값
# 모든 가능한 좌표 조합?
# 각 행과 열에 정확히 1개


# visited = [[False] * n for _ in range(n)]

r_visited = [False] * n
c_visited = [False] * n
answer = 0
def dfs(r, selected):
    global answer
    if len(selected) == n:
        # print(selected)
        sum_sel = 0
        for _r, _c in selected:
            sum_sel += grid[_r][_c]

        answer = max(answer, sum_sel)
        return

    for c in range(n):
        # if r_visited[r] == True:
        #     continue
        if c_visited[c] == True:
            continue

        r_visited[r] = True
        c_visited[c] = True

        selected.append((r,c))

        dfs(r+1, selected)

        r_visited[r] = False
        c_visited[c] = False
        selected.pop()
        
dfs(0, [])
print(answer)