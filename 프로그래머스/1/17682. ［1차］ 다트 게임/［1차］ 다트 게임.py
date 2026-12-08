def solution(dartResult):
    dR_list = ['']
    for text in dartResult:
        if text == 'S' or text == 'D' or text == 'T' or text == '*' or text == '#':
            dR_list.append(text)
        else:
            if type(dR_list[-1]) == int:
                dR_list[-1] = int(str(dR_list[-1]) + text)
            else:
                dR_list.append(int(text))
    dR_list.pop(0)
    answer = []
    for i in range(1, len(dR_list)):
        if dR_list[i] == 'S':
            answer.append(dR_list[i - 1])
        elif dR_list[i] == 'D':
            answer.append(dR_list[i - 1] ** 2)
        elif dR_list[i] == 'T':
            answer.append(dR_list[i - 1] ** 3)
        elif dR_list[i] == '*':
            if len(answer) == 1:
                answer[0] *= 2
            else:
                answer[-2] *= 2
                answer[-1] *= 2
        elif dR_list[i] == '#':
            answer[-1] = -answer[-1]
    return sum(answer)