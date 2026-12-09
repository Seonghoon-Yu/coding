n = int(input())

# Please write your code here.

visited = [False] * (n+1)


def dfs(selected):
    if len(selected) == n:
        print(*selected)
        return
    
    for i in range(1, n+1):
        if visited[i] == True:
            continue

        selected.append(i)
        visited[i] = True

        dfs(selected)

        selected.pop()
        visited[i] = False
    
dfs([])