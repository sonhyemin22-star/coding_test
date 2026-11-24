def solution(n, m, section):
    answer = 0
    i = 0
    j = 0
    while section[i] + m < n:
        if m != 1:
            if section[j] in range(section[i], (section[i] + m)):
                if section[j] == section[-1] and (section[i] + m - 1) in range(n + 1):
                    answer += 1
                    return answer
                else:
                    j += 1
            elif not section[j] in range(section[i], (section[i] + m)):
                answer += 1
                i = j
            elif section[i] + m == n:
                answer += 1
                return answer
        else:
            return len(section)
    answer += 1
    return answer