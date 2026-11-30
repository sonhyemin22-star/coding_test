N = int(input())
R = list(map(int, input().split()))
answer = 0
for num in R:
    if num == 1:
        continue
    elif num <= 3:
        answer += 1
    else:
        for i in range(2, (int(num ** 0.5) + 1)):
            if num % i == 0:
                break
        else:
            answer += 1
print(answer)