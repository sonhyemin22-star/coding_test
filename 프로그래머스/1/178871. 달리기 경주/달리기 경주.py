def solution(players, callings):
    rank = {}
    for i, player in enumerate(players):
        rank[player] = i
    for call in callings:
        i = rank[call]
        front = players[i - 1]
        players[i - 1], players[i] = call, front
        rank[call], rank[front] = i - 1, i
    rank = dict(sorted(rank.items(), key=lambda x : x[1]))
    return list(rank.keys())