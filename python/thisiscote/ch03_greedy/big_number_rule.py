'''
[큰 수의 법칙] (이코테 Ch3 실전 문제)

입력
첫째 줄에 N(2 <= N <= 1000), M(1 <= M <= 10000), K(1 <= K <= 10000)가
공백으로 구분되어 주어진다.
둘째 줄에 N개의 자연수가 공백으로 구분되어 주어진다. 각 자연수는 1 이상 10,000 이하.
K는 항상 M보다 작거나 같다.

출력
첫째 줄에 큰 수의 법칙에 따라 더해진 답을 출력한다.

입력 예시
5 8 3
2 4 5 4 6

출력 예시
46
'''
n, m, k = map(int, input().split())
data = list(map(int, input().split()))

data.sort(reverse=True)
first = data[0]
second = data[1]

# sol1
def solution(n, m, k):
    result = 0
    while True:
        for i in range(k):
            if m == 0:
                break
            result += first
            m -= 1
        if m == 0:
            break
        result += second
        m -= 1

    return result

# sol2
def solution2(n, m, k):
    cnt = m // (k+1)
    result = m%(k+1) * first + first*cnt*k + second*cnt
    
    return result

print(solution(n,m,k), solution2(n,m,k))