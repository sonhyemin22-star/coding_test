def solution(schedules, timelogs, startday):
    start = []
    for s in schedules:
        if str(s + 10)[-2] < '6':
            start.append(s + 10)
        elif str(s + 10)[-2] >= '6':
            start.append(s + 10 - 60 + 100)
    for t in range(len(timelogs)):
        if (6 - startday) != -1:
            timelogs[t].pop(6 - startday)
            timelogs[t].pop(6 - startday)
        elif (6 - startday) == -1:
            timelogs[t].pop(6 - startday)
            timelogs[t].pop(0)
    answer = len(start)
    for i, st in enumerate(start):
        for j in range(len(timelogs[0])):
            if timelogs[i][j] > st:
                answer -= 1
                break
    return answer