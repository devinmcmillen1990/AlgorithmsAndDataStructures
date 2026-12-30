class BruteForceStringReplacementSolution:
    def isValid(self, s: str) -> bool:
        while s:
            shorter = s.replace("()", "").replace("[]", "").replace("{}", "")
            if shorter == s:
                return False
            s = shorter
        return True
