def solution(board, moves):
    dolls = []
    for move in moves:
        for i in range(len(board)):
            if board[i][move - 1] != 0:
                dolls.append(board[i][move - 1])
                board[i][move - 1] = 0
                break
    answer = 0
    new_dolls = []
    for doll in dolls:
        new_dolls.append(doll)
        if len(new_dolls) >= 2:
            if new_dolls[-2] == new_dolls[-1]:
                answer += 2
                new_dolls.pop()
                new_dolls.pop()
    return answer