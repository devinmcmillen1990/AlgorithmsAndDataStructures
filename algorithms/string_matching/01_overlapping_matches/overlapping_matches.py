from algorithms.string_matching.string_matching import prefix_lengths


def occurrences(text: str, pattern: str) -> list[int]:
    if not pattern:
        raise ValueError("The pattern must be nonempty")
    prefix = prefix_lengths(pattern)
    matched = 0
    starts = []
    for i, c in enumerate(text):
        while matched and pattern[matched] != c:
            matched = prefix[matched - 1]
        if pattern[matched] == c:
            matched += 1
        if matched == len(pattern):
            starts.append(i + 1 - matched)
            matched = prefix[matched - 1]
    return starts
