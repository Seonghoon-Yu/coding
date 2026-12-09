n = int(input())
A = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.


# 1번 지점에서 출발하여, 모든 지점을 정확히 딱 한번씩만 방문하고 다시 1번.
# i에서 j로 이동하는데 드는 비용 A
# 모든 정점을 겹치지 않게 방문하고 되돌아오는데 필요한 최소 비용의 합.

'''
1. 4번 순열
2. cost 계산
'''

answer = float('inf')
visited = [False] * (n+1)

def dfs(selected):
    global answer

    if len(selected) == n-1:
        
        total = [1] + selected + [1]
        cost = 0
        
        for i in range(len(total)-1):
            cur = total[i] -1
            next = total[i+1] -1

            if A[cur][next] == 0:
                return

            cost += A[cur][next]

        answer = min(cost, answer)
        return

    for i in range(2, n+1):
        if visited[i] == True:
            continue
        
        visited[i] = True
        selected.append(i)

        dfs(selected)

        visited[i] = False
        selected.pop()

dfs([])
print(answer)