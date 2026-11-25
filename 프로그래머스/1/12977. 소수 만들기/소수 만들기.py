from itertools import combinations
def solution(nums):
    answer = 0
    combs = list(combinations(nums, 3))
    for comb in combs:
        for n in range(2, (int(sum(comb) ** 0.5) + 1)):
            count = 0
            if sum(comb) % n == 0:
                break
            count += 1
        if count != 0:
            answer += 1
    return answer