n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

# 0은 빈공간
# 1은 / 모양
# 2는 \ 모양

# 값이 1이나 2일 경우 구슬이 해당 위치로 진입했을 때, 
# 바에 부딪혀 진행방향이 바뀌게 되고,
# 진행하던 구술이 격자 밖으로 나가게 되면 게임 끝.
# 구슬 한 칸 움직이는 데는 1초의 시간
# 격자 안으로 들어가는 시간과 밖으로

# 구슬은 단 하나, 4xN개의 지점 중 한곳에서 정해진 방향으로만 시작 가능

# 시작점을 적절하게 선탁하여 격자 밖으로 나는 데까지 걸리는 시간이 최대

'''
1. 모든 시작 지점 완전 탐색
    어떻게?

2. 현재 진행 방향 기록.

3. 1또는 2 만날시에 현재 진행 방향에 기반하여 진행방향 switch
    어떻게? 1 / 2 \ , 90도인데 왼쪽, 오른쪽, 위, 아래 만날시 하드코딩?

'''

def simulate(r, c, dr, dc):
    '''
    '''
    t = 1

    while True:
        
        # 현재가 격자 밖
        if not (0 <= r < n and 0 <= c < n):
            return t
        
        if grid[r][c] == 1:
            '''
            /
            1, 0 -> 0, -1
            0, 1 -> -1, 0
            -1, 0 -> 0, 1
            0, -1 -> 1, 0
            '''
            dr, dc = -dc, -dr
        elif grid[r][c] == 2:
            '''
            \
            1, 0 -> 0, 1
            0, 1 -> 1, 0
            -1, 0 -> 0, -1

            '''
            dr, dc = dc, dr
        

        r += dr
        c += dc
        

        t += 1


answer = 0
for i in range(n):
    # 위에서
    answer = max(answer, 
                simulate(0, i, 1, 0)
                )
    
    # 아래에서
    answer = max(answer,
                simulate(n-1, i, -1, 0)
                )
    
    # 오른쪽
    answer = max(answer,
                simulate(i, 0, 0, 1)
                )

    # 왼쪽
    answer = max(answer,
                simulate(i, n-1, 0, -1)
                )

print(answer)