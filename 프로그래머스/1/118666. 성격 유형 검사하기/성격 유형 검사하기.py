def solution(survey, choices):
    score = {1: 3, 2: 2, 3: 1, 4: 0, 5: 1, 6: 2, 7: 3}
    result = {'R': 0, 'T': 0, 'C': 0, 'F': 0, 'J': 0, 'M': 0, 'A': 0, 'N': 0}
    for s, c in zip(survey, choices):
        if c == 1 or c == 2 or c == 3:
            result[s[0]] += score[c]
        elif c == 5 or c == 6 or c == 7:
            result[s[1]] += score[c]
    cha = list(dict(sorted(result.items(), key=lambda x : (-x[1], x[0]))).keys())
    answer = ''
    return answer + cha[min(cha.index('R'), cha.index('T'))] + cha[min(cha.index('C'), cha.index('F'))] + cha[min(cha.index('J'), cha.index('M'))] + cha[min(cha.index('A'), cha.index('N'))]