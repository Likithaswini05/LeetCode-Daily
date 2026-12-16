def solve(*args):
    intervals=args[0] if args else []
    if not intervals:
        return []
    # sort by start (default tuple ordering works)
    intervals=sorted(intervals)
    merged=[]
    cur_start,cur_end=intervals[0]
    for s,e in intervals[1:]:
        if s<=cur_end:  # overlap
            if e>cur_end:
                cur_end=e
        else:
            merged.append([cur_start,cur_end])
            cur_start,cur_end=s,e
    merged.append([cur_start,cur_end])
    return merged
