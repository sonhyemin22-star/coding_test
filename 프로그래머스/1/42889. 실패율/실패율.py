def solution(N, stages):
    fail = {}
    stages.sort()
    for stage in range(1, (N + 1)):
        if not stage in stages:
            fail[stage] = 0
        else:
            f = stages.count(stage) / (len(stages) - stages.index(stage))
            fail[stage] = f
    answer = dict(sorted(fail.items(), key=lambda x : (-x[1], x[0])))
    return list(answer.keys())