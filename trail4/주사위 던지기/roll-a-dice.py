n, m, r, c = map(int, input().split())
directions = input().split()

r -= 1
c -= 1


# 주사위 6면
top = 1
bottom = 6

right = 3
left = 4

front = 2
back = 5


grid = [[0] * n for _ in range(n)]

# 처음 놓인 위치에도 아랫면 숫자 기록
grid[r][c] = bottom


for dir in directions:

    # 1. 먼저 다음 위치 계산
    if dir == 'R':
        nr, nc = r, c + 1

    elif dir == 'L':
        nr, nc = r, c - 1

    elif dir == 'D':
        nr, nc = r + 1, c

    else:  # U
        nr, nc = r - 1, c


    # 2. 격자 밖이면 주사위를 굴리지 않음
    if not (0 <= nr < n and 0 <= nc < n):
        continue


    # 3. 이동 가능할 때만 주사위 굴리기

    if dir == 'R':
        # 오른쪽 면이 바닥으로
        top, right, bottom, left = \
            left, top, right, bottom

    elif dir == 'L':
        # 왼쪽 면이 바닥으로
        top, left, bottom, right = \
            right, top, left, bottom

    elif dir == 'D':
        # 앞면이 바닥으로
        top, front, bottom, back = \
            back, top, front, bottom

    else:  # U
        # 뒷면이 바닥으로
        top, back, bottom, front = \
            front, top, back, bottom


    # 4. 위치 이동
    r, c = nr, nc


    # 5. 현재 아랫면 숫자를 격자에 기록
    grid[r][c] = bottom


answer = 0

for r in range(n):
    for c in range(n):
        answer += grid[r][c]

print(answer)