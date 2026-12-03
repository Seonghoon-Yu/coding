N = int(input())
r, c = map(int, input().split())

r -= 1
c -= 1

grid = [list(input()) for _ in range(N)]

def is_range(r, c):
    return 0<=r<N and 0<=c<N

# 0: 오른쪽
# 1: 아래
# 2: 왼쪽
# 3: 위
block = [
    (0, 1),
    (1, 0),
    (0, -1),
    (-1, 0)
]

cur_d = 0

# visited[r][c][d]
visited = [
    [[False] * 4 for _ in range(N)]
    for _ in range(N)
]

time = 0



while True:
    if visited[r][c][cur_d] == True:
        print(-1)
        break

    visited[r][c][cur_d] = True

    ## 현재 방향 앞을 기준으로 해야됌.
    dr, dc = block[cur_d]
    nr, nc = r+dr, c+dc

    ### 현재 방향 앞이 격자 밖
    if not is_range(nr, nc):
        time += 1
        print(time)
        break

    ### 현재 방향 앞이 벽일때
        ## 반시계 회전
    if grid[nr][nc] == '#':
        cur_d = (cur_d + 3) % 4
        continue

    ## 현재 방향 앞의 오른쪽 확인
    right_d = (cur_d + 1) % 4
    right_dr, right_dc = block[right_d]
    right_nr, right_nc = nr+right_dr, nc+right_dc

    ## 벽이 아니면 앞으로 이동 후 오른쪽 회전
    if is_range(right_nr, right_nc) and grid[right_nr][right_nc] != '#':
        time += 1
        r, c = nr, nc
        cur_d = right_d
        continue
    ## 벽이면 앞으로 이동 후 방향 고정
    elif is_range(right_nr, right_nc) and grid[right_nr][right_nc] == '#':
        time += 1
        r, c = nr, nc
        continue
    ## 

    












# while True:

#     # 같은 위치 + 같은 방향을 또 만남
#     # 앞으로 똑같은 행동이 반복됨
#     if visited[r][c][d]:
#         print(-1)
#         break

#     visited[r][c][d] = True


#     # 현재 바라보는 방향의 앞칸
#     dr, dc = block[d]

#     nr = r + dr
#     nc = c + dc


#     # 1. 앞이 격자 밖
#     if not (0 <= nr < N and 0 <= nc < N):
#         print(time + 1)
#         break


#     # 2. 앞이 벽
#     if grid[nr][nc] == "#":

#         # 반시계 방향
#         d = (d + 3) % 4

#         # 이동하지 않았으므로 시간 그대로
#         continue


#     # 여기부터는 앞칸이 빈칸


#     # 현재 방향 기준 오른쪽 방향
#     right_d = (d + 1) % 4

#     right_dr, right_dc = block[right_d]

#     # "앞으로 한 칸 갔다고 가정했을 때"
#     # 그 위치의 오른쪽
#     rr = nr + right_dr
#     rc = nc + right_dc


#     # 일단 앞으로 1칸 이동
#     r = nr
#     c = nc
#     time += 1


#     # 앞칸 기준 오른쪽에 벽이 없다면
#     # 오른쪽으로 방향을 꺾음
#     if not (
#         0 <= rr < N
#         and 0 <= rc < N
#         and grid[rr][rc] == "#"
#     ):
#         d = right_d