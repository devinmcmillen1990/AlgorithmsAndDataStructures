class FrequencyCountingWithTwoHashTablesSolution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count_s, count_t = {}, {}
        for s_char, t_char in zip(s, t):
            count_s[s_char] = count_s.get(s_char, 0) + 1
            count_t[t_char] = count_t.get(t_char, 0) + 1
        return count_s == count_t
