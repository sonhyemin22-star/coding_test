def solution(n):
    if n == 2:
        return 1
    elif n == 3:
        return 2
    else:
        answer = 2
        for i in range(4, (n + 1)):
            for j in range(2, (int(i ** 0.5) + 1)):
                if i % j == 0:
                    break
            else:
                answer += 1
        return answer