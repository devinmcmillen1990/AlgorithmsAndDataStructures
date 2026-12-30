CHAR_MAP = {")": "(", "]": "[", "}": "{"}


class StackAndCharacterMapSolution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if char not in CHAR_MAP:
                stack.append(char)
            elif not stack or stack.pop() != CHAR_MAP[char]:
                return False
        return not stack
