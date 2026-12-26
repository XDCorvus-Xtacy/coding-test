'''
[상하좌우] (이코테 Ch4 예제 문제 p.110)

입력
- 첫째 줄에 공간의 크기를 나타내는 N이 주어진다. (1 <= N <= 100)
- 둘째 줄에 여행가 A가 이동할 계획서 내용이 주어진다 (1 <= 이동횟수 <= 100)

출력
- 첫째 줄에 여행가 A가 최종적으로 도착할 지점의 좌표 (X, Y)를 공백으로 구분하여 출력한다.
'''
def solution(n, plan):
    x, y = 1, 1
    x_move = {"L": -1, "R": 1}
    y_move = {"U": -1, "D": 1}

    for step in plan:
        if step in x_move:
            result = x + x_move[step]
            if result >= 1 and result <= n:
                x = result
        elif step in y_move:
            result = y + y_move[step]
            if result >= 1 and result <= n:
                y = result

    return y, x

n = int(input())
plan = map(str, input().split())

print(*solution(n, plan))