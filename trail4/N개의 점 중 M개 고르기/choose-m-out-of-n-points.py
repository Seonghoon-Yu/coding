n, m = map(int, input().split())
points = [tuple(map(int, input().split())) for _ in range(n)]

# Please write your code here.

## N개 좌표 주어졌을 때, 점 M개를 적절히 선택하여 선택한 점들 중 거리가 가장 먼 두점 사이의 거리가 최솟값.

# M개 적절히 선택해서 가장 먼 두점 사이의 거리가 최소.

## n개중에 m개 선택. 그리고 dist가 가장 큰거 고르고 그 중에서 최소
answer = float('inf')


def cal_dist(x1,y1,x2,y2):
    dist = ((x2-x1) ** 2 + (y2-y1) ** 2)
    return dist

def dfs(index, total):
    global answer

    if len(total) == m:
        ## 주어진 point에 대하여 모든 dist를 계산하고 가장 큰 dist

        max_dist = 0
        for i in range(len(total)):
            prev_x, prev_y = total[i]

            for j in range(i+1, len(total)):
                next_x, next_y = total[j]
                dist = cal_dist(prev_x, prev_y, next_x, next_y)
                max_dist = max(dist, max_dist)
        answer = min(answer, max_dist)

        return


    for i in range(index, len(points)):
        total.append(points[i])
        dfs(i+1, total)
        total.pop()


dfs(0,[])
print(int(answer))