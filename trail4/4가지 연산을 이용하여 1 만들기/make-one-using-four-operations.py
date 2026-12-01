N = int(input())

# Please write your code here.


# visited = [False] * (N+1) ######### count 저장 0 1 2 3 4 5 6 7 8 9 10 만약에 이전 카운트보다 크면 count 관리까지 함께?
# c_map = [0] * (N+1)


def bfs():
    from collections import deque

    queue = deque()
    queue.append((N,0))

    # visited[N] = True

    visited = set()

    while queue:
        n, count = queue.popleft()

        if n == 1:
            return count
        

        ###### Next number로 따로 관리하고 visited 관리
        # print(n)
        next_num = [
            n-1, n+1
        ]

        if n % 2 == 0:
            next_num.append(n // 2)
        
        if n % 3 == 0:
            next_num.append(n // 3)

        for num in next_num:
            if num not in visited:
                visited.add(num)
                queue.append((num, count+1))

count = bfs()

print(count)