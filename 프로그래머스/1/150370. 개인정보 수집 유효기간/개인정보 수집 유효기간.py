def solution(today, terms, privacies):
    term = {}
    for x in terms:
        if len(x) == 3:
            term[x[0]] = int(x[-1])
        elif len(x) == 4:
            term[x[0]] = int(x[-2:])
        elif len(x) == 5:
            term[x[0]] = int(x[-3:])
    privacy = {}
    for i, y in enumerate(privacies):
        end_d = int(y[-4:-2]) - 1
        if end_d > 0 and end_d < 10:
            end_m = int(y[5:7]) + term[y[-1]]
            if end_m < 10:
                privacy[i + 1] = y[:4] + '0' + str(end_m) + '0' + str(end_d)
            elif end_m >= 10 and end_m <= 12:
                privacy[i + 1] = y[:4] + str(end_m) + '0' + str(end_d)
            elif end_m > 12:
                count = 0
                while end_m > 12:
                    end_m -= 12
                    count += 1
                if end_m < 10:
                    privacy[i + 1] = str(int(y[:4]) + count) + '0' + str(end_m) + '0' + str(end_d)
                elif end_m >= 10 and end_m <= 12:
                    privacy[i + 1] = str(int(y[:4]) + count) + str(end_m) + '0' + str(end_d)
        elif end_d >= 10 and end_d <= 27:
            end_m = int(y[5:7]) + term[y[-1]]
            if end_m < 10:
                privacy[i + 1] = y[:4] + '0' + str(end_m) + str(end_d)
            elif end_m >= 10 and end_m <= 12:
                privacy[i + 1] = y[:4] + str(end_m) + str(end_d)
            elif end_m > 12:
                count = 0
                while end_m > 12:
                    end_m -= 12
                    count += 1
                if end_m < 10:
                    privacy[i + 1] = str(int(y[:4]) + count) + '0' + str(end_m) + str(end_d)
                elif end_m >= 10 and end_m <= 12:
                    privacy[i + 1] = str(int(y[:4]) + count) + str(end_m) + str(end_d)
        elif end_d == 0:
            end_d = 28
            end_m = int(y[5:7]) - 1 + term[y[-1]]
            if end_m < 10:
                privacy[i + 1] = y[:4] + '0' + str(end_m) + str(end_d)
            elif end_m >= 10 and end_m <= 12:
                privacy[i + 1] = y[:4] + str(end_m) + str(end_d)
            elif end_m > 12:
                count = 0
                while end_m > 12:
                    end_m -= 12
                    count += 1
                if end_m < 10:
                    privacy[i + 1] = str(int(y[:4]) + count) + '0' + str(end_m) + str(end_d)
                elif end_m >= 10 and end_m <= 12:
                    privacy[i + 1] = str(int(y[:4]) + count) + str(end_m) + str(end_d)
    today_int = int(today[:4] + today[5:7] + today[-2:])
    answer = []
    for j in range(1, (len(privacies) + 1)):
        if int(privacy[j]) < today_int:
            answer.append(j)
    return answer