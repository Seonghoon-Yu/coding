n = int(input())
grid = [list(input()) for _ in range(n)]

# Please write your code here.
'''
DFS + 맨해튼 거리 풀이
'''


def menhaten(sr,sc,er,ec,seq):

    dist = 0

    prev_r, prev_c = sr, sc

    for coin, r, c in seq:
        dist += abs(r-prev_r) + abs(c-prev_c)
        prev_r, prev_c = r, c
    
    dist += abs(er-prev_r) + abs(ec-prev_c)

    return dist
answer = 1000
def dfs(index, total):
    global answer
    if len(coins) < 3:
        return 

    if len(total) == 3:
        # print(total)
        dist = menhaten(sr,sc,er,ec,total)
        answer = min(answer, dist)
        ########### [1,2,3] # 이 순서로 벙문
        return

    for i in range(index, len(coins)):
        coin, r, c = coins[i]
        total.append((coin,r,c))
        dfs(i+1, total)
        total.pop()


coins = []
for r in range(n):
    for c in range(n):
        if grid[r][c] == 'S':
            sr, sc = r, c
        if grid[r][c] == 'E':
            er, ec = r, c
        if grid[r][c].isdigit():
            coins.append((int(grid[r][c]), r, c))


coins.sort()
# print(coins)
dfs(0,[])

if len(coins) < 3:
    print(-1)
else:
    print(answer)


'''
BFS 풀이
'''
'''
# 시작점에서 출발하여 최소 3개 동전 수집하여 도착점.
# 동전은 번호가 증가하는 순서대로 수집.
# 지나가도 동준 수집 안해도되고 같은 위치 2번 이상 ㅣ나가는것도 허용

block = [
    (1,0),
    (-1,0),
    (0,1),
    (0,-1)
]

# 3개 동전 수집해서 도착지에 도달하기 위한 최소 이동 횟수


# 시각점, bfs, 이전 동전 보다 크면 수집, pop, 

for r in range(n):
    for c in range(n):
        if grid[r][c] == 'S':
            start = r,c
        if grid[r][c] == 'E':
            end = r,c

from collections import deque

## visited[r][c][count][last]
visited = [
    [
        [
            [False] * 10 for _ in range(4)
    ] for _ in range(n)
    ]
    for _ in range(n)
]


def bfs(r,c):
    
    ###### 어떤걸 append r,c,count,last,dist
    queue = deque()
    queue.append((r,c,0,0,0))

    visited[r][c][0][0] = True

    while queue:
        r, c, count, last, dist = queue.popleft()

        if count == 3 and (r,c) == end:
            return dist

        for dr, dc in block:
            nr, nc = r+dr, c+dc

            if not(0<=nr<n and 0<=nc<n):
                continue
            
            ### 동전 먹는 경우
            if grid[nr][nc].isdigit():
                coin = int(grid[nr][nc])

                if last < coin and count < 3: # 큰 경우
                    if not visited[nr][nc][count+1][coin]:
                        queue.append((nr,nc,count+1,coin,dist+1))
                        visited[nr][nc][count+1][coin] = True

            ## 아닌 경우
            if not visited[nr][nc][count][last]:
                queue.append((nr,nc,count,last,dist+1))
                visited[nr][nc][count][last] = True

    return -1



dist = bfs(*start)
print(dist)
'''