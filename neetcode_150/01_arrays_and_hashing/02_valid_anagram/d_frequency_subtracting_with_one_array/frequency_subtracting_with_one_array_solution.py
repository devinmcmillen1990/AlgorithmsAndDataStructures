class FrequencySubtractingWithOneArray:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        frequencies = [0] * 26
        base = ord('a')
        for char in s:
            frequencies[ord(char) - base] += 1
        for char in t:
            index = ord(char) - base
            frequencies[index] -= 1
            if frequencies[index] < 0:
                return False
        return True
