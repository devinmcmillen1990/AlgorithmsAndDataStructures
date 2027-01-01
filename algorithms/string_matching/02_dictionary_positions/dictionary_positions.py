from algorithms.string_matching.string_matching import DictionaryMatcher


def positions(text: str, words: list[str]) -> list[list[int]]:
    results: list[list[int]] = [[] for _ in words]
    for end, i in DictionaryMatcher(words).matches(text):
        results[i].append(end - len(words[i]))
    return results
