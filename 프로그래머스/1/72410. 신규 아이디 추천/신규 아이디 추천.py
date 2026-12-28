def solution(new_id):
    new_id = new_id.lower()
    p = 'abcdefghijklmnopqrstuvwxyz0123456789-_.'
    for w in new_id:
        if w not in p:
            new_id = new_id.replace(w, '')
    while '..' in new_id:
        new_id = new_id.replace('..', '.')
    if new_id[0] == '.':
        new_id = new_id[1:]
    if len(new_id) >= 1:
        if new_id[-1] == '.':
            new_id = new_id[:-1]
    if len(new_id) == 0:
        new_id = 'a'
    if len(new_id) >= 16:
        new_id = new_id[:15]
        if new_id[-1] == '.':
            new_id = new_id[:-1]
    while len(new_id) <= 2:
        new_id += new_id[-1]
    return new_id