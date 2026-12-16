def solution(numbers, hand):
    answer = ''
    left = [3, 0]
    right = [3, 2]
    for num in numbers:
        if num == 1 or num == 4 or num == 7:
            answer += 'L'
            if num == 1:
                left = [0, 0]
            elif num == 4:
                left = [1, 0]
            else:
                left = [2, 0]
        if num == 3 or num == 6 or num == 9:
            answer += 'R'
            if num == 3:
                right = [0, 2]
            elif num == 6:
                right = [1, 2]
            else:
                right = [2, 2]
        if num == 2 or num == 5 or num == 8 or num == 0:
            if num == 2:
                left_d = abs(left[0] - 0) + abs(left[1] - 1)
                right_d = abs(right[0] - 0) + abs(right[1] - 1)
                if left_d > right_d:
                    answer += 'R'
                    right = [0, 1]
                elif left_d < right_d:
                    answer += 'L'
                    left = [0, 1]
                else:
                    answer += hand[0].upper()
                    if hand == 'left':
                        left = [0, 1]
                    else:
                        right = [0, 1]
            elif num == 5:
                left_d = abs(left[0] - 1) + abs(left[1] - 1)
                right_d = abs(right[0] - 1) + abs(right[1] - 1)
                if left_d > right_d:
                    answer += 'R'
                    right = [1, 1]
                elif left_d < right_d:
                    answer += 'L'
                    left = [1, 1]
                else:
                    answer += hand[0].upper()
                    if hand == 'left':
                        left = [1, 1]
                    else:
                        right = [1, 1]
            elif num == 8:
                left_d = abs(left[0] - 2) + abs(left[1] - 1)
                right_d = abs(right[0] - 2) + abs(right[1] - 1)
                if left_d > right_d:
                    answer += 'R'
                    right = [2, 1]
                elif left_d < right_d:
                    answer += 'L'
                    left = [2, 1]
                else:
                    answer += hand[0].upper()
                    if hand == 'left':
                        left = [2, 1]
                    else:
                        right = [2, 1]
            else:
                left_d = abs(left[0] - 3) + abs(left[1] - 1)
                right_d = abs(right[0] - 3) + abs(right[1] - 1)
                if left_d > right_d:
                    answer += 'R'
                    right = [3, 1]
                elif left_d < right_d:
                    answer += 'L'
                    left = [3, 1]
                else:
                    answer += hand[0].upper()
                    if hand == 'left':
                        left = [3, 1]
                    else:
                        right = [3, 1]
    return answer