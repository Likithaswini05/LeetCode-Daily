def solve(*args):
    s = args[0] if args else ""
    filtered = []
    for ch in s:
        if ch.isalnum():
            filtered.append(ch.lower())
    i, j = 0, len(filtered) - 1
    while i < j:
        if filtered[i] != filtered[j]:
            return False
        i += 1
        j -= 1
    return True
