def solve(*args):
    s = args[0] if args else ""
    left = 0
    max_len = 0
    char_index = {}
    for right, ch in enumerate(s):
        if ch in char_index and char_index[ch] >= left:
            left = char_index[ch] + 1
        char_index[ch] = right
        cur_len = right - left + 1
        if cur_len > max_len:
            max_len = cur_len
    return max_len
