N, M, K = map(int, input().split())

x, y = [], []
for _ in range(M):
    xi, yi = map(int, input().split())
    x.append(xi)
    y.append(yi)

d, p = [], []
for _ in range(K):
    di, pi = input().split()
    d.append(di)
    p.append(int(pi))


# Please write your code here.

'''
1. 사과 좌표 저장.


2. queue에 (몸통, 몸통, 머리)

3. D 이동. 머리 append, 사과 안만나면 pop left

4. 종료조건 어떻게? 


'''

apple = []
for r, c in zip(x,y):
    apple.append((r-1,c-1))

from collections import deque
r, c = 0,0
queue = deque()
queue.append((r,c))

t = 0
for dir, dist in zip(d, p):
    if dir == "R":
        dr, dc = 0, 1
    elif dir == "L":
        dr, dc = 0, -1
    elif dir == 'U':
        dr, dc = -1, 0
    elif dir == 'D':
        dr, dc = 1, 0
    

    next_r, next_c = [], []
    terminate = False
    for times in range(1, dist+1):
        t += 1
        nr, nc = r + times*dr, c + times*dc

        ## 밖인 경우
        if not (0<=nr<N and 0<=nc<N):
            terminate = True
            break
    
        ## 사과를 만난 경우
        if (nr, nc) in apple:
            ## 몸이 꼬인 경우
            if (nr, nc) in queue:
                terminate = True
                break
            
            apple.remove((nr,nc))
            queue.append((nr,nc))
            
        ## 사과를 만나지 않은 경우
        else:
            _, _ = queue.popleft()
            if (nr, nc) in queue:
                terminate = True
                break
            queue.append((nr,nc))
            

    if terminate:
        break

    r, c = nr, nc



print(t)
