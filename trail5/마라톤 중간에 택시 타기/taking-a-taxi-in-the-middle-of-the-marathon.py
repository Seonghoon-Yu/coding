n = int(input())
points = [tuple(map(int, input().split())) for _ in range(n)]
x = [p[0] for p in points]
y = [p[1] for p in points]

# Please write your code here.
'''
N개의 체크포인트
1번 체크포인트에서 시작해서 모든 체크포인트 순서대로 방문 후 N번 체크포인트에서 마라톤 끝
1개 몰래 건너뜀.
1번과 N번 체크포인트는 안건너뜀.

'''

'''
첫번째 줄에 체크포인트 개수 N
그리고 체크포인트 위치 x, y가 공백을 사이에 두고 주어짐.

'''

def manhattan(x1, y1, x2, y2):
    return abs(x2-x1) + abs(y2-y1)


L = [0] * n
R = [0] * n

for i in range(1, n):
    L[i] = L[i-1] + manhattan(x[i-1], y[i-1], x[i], y[i])

for i in range(n-2, 0, -1):
    R[i] = R[i+1] + manhattan(x[i+1], y[i+1], x[i], y[i])

INF = float('inf')
dp = [INF] * n
'''
점화식
i는 i번째가 빠짐.
dp[i] = L[i-1] + manhattan(x[i-1], y[i-1], x[i+1], y[i+1]) R[i+1]
'''
for i in range(1, n-1):
    dp[i] = L[i-1] + manhattan(x[i-1], y[i-1], x[i+1], y[i+1]) + R[i+1]
# print(L)
# print(R)
# print(dp)
print(min(dp))