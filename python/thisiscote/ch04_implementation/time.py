'''
[시각] (이코테 Ch4 예제 문제 p.113)

입력
첫째 줄에 정수 N이 입력된다. (0 <= N <= 23)

출력
00시 00분 00초부터 N시 59분 59초까지의 모든 시각 중에서 3이 하나라도 포함되는 모든 경우의
수를 출력한다.
'''
def solution(n):
    second = 15     # 초에 3이 포함된 경우
    minute = 15 * 60 + 45 * second  # 분에 3이 포함된 경우 + 나머지 경우의 수

    result = 0
    for i in range(n+1):
        if "3" in str(i):
            result += 60 * 60
        else:
            result += minute

    return result

n = int(input())

print(solution(n))


'''
가설: 한 시간 안에 3이 한 개라도 들어있는 경우는 다 똑같음. 결국 이 숫자를 구한 다음에 n을 곱하면 됨.
추가적으로 n에 3이 들어간 경우는 모든 시각이 다 해당되므로 이 경우만 예외적으로 처리함.
'''