from collections import Counter
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = []
        for word in strs:
            counts = Counter(word)
            for group in groups:
                if counts == Counter(group[0]):
                    group.append(word)
                    break
            else:
                groups.append([word])
        return groups
