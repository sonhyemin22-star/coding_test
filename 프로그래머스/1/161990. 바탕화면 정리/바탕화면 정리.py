def solution(wallpaper):
    file = []
    answer = []
    for i in range(len(wallpaper)):
        if '#' not in wallpaper[i]:
            continue
        else:
            for j in range(len(wallpaper[i])):
                if wallpaper[i][j] == '#':
                    file.append([i, j])
    file.sort(key=lambda x : x[0])
    answer.append(file[0][0])
    file.sort(key=lambda x : x[1])
    answer.append(file[0][1])
    file.sort(key=lambda x : -x[0])
    answer.append(file[0][0] + 1)
    file.sort(key=lambda x : -x[1])
    answer.append(file[0][1] + 1)
    return answer