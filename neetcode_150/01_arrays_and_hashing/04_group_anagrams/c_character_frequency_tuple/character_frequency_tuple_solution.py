from typing import List


class CharacterFrequencyTupleSolution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for word in strs:
            counts = [0] * 26
            for char in word:
                char_index = ord(char) - ord('a')
                counts[char_index] += 1
            key = tuple(counts)
            if key in anagrams:
                anagrams[key].append(word)
            else:
                anagrams[key] = [word]
        return list(anagrams.values())
