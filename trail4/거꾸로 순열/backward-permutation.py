n = int(input())

# Please write your code here.

visited = [False] * (n+1)

def dfs(selected):
    if len(selected) == n:
        print(*selected)
        return
    
    for i in range(n, 0, -1):
        if visited[i] == True:
            continue
        
        visited[i] = True
        selected.append(i)

        dfs(selected)

        visited[i] = False
        selected.pop()

dfs([])