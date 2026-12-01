def solution(cards1, cards2, goal):
    for word in goal:
        if len(cards1) != 0:
            if word == cards1[0]:
                cards1.pop(0)
                continue
            else:
                if len(cards2) != 0:
                    if word == cards2[0]:
                        cards2.pop(0)
                        continue
                    else:
                        return 'No'
                else:
                    return 'No'
        else:
            if len(cards2) != 0:
                if word == cards2[0]:
                    cards2.pop(0)
                    continue
                else:
                    return 'No'
            else:
                return 'No'
    return 'Yes'