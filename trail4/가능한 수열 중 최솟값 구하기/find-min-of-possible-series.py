n = int(input())

# Please write your code here.


## 임의의 길이를 갖는 두 개의 인접한 연속 부분 수열이 동일한 경우, 불가능한 수열.


######## 똑같은게 두개?
## 인접한 연속한게 주어짐.


## 뒤에서부터 size를 늘려가면서 check


# while i < n:

# 수열 생성

def sequence(seq):
    possible = True
    for size in range(1, len(seq) // 2 +1):
        for i in range(len(seq)-size):
            if seq[i:i+size] == seq[i+size:i+size+size]:
                possible = False
                return possible
    
    return possible

def dfs(total):
    # if len(total) >= n:
    #     return
    possible = False
    if len(total) >= n:
        possible = sequence(total)
        if possible:
            import sys
            # print(total)
            for t in total:
                print(t, end='')

            sys.exit()

        return possible

    for i in range(4,7):
        total.append(i)
        if sequence(total):
            if dfs(total):
                return
        total.pop()

    return possible
dfs([])