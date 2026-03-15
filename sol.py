# problem link: https://codeforces.com/gym/104936/problem/B

def solve(N, M, d):    
    d.sort()
    count = 0 # number of questions solved
    time_used = 0

    for i in range(len(d)):
        if time_used + d[i] > M:
            break
        count += 1
        time_used += d[i]

    print(M + count)


if __name__ == "__main__":
    # 4 7 [4, 7]
    # 1 2 3 4
    T = int(input())

    for _ in range(T):
       N, M = map(int, input().split())
       d = list(map(int, input().split()))

       solve(N, M, d)