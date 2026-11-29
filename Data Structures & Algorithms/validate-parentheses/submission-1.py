class Solution:
    def isValid(self, s: str) -> bool:
        bracket = []
        dict = {'(':')','{':'}','[':']'}
        for ch in s:
            if ch == '(' or ch == '[' or ch == '{':
                bracket.append(ch)
                continue
            if ch == ')' or ch == ']' or ch == '}':
                if len(bracket) == 0:
                    return False
                elif ch == dict[bracket[-1]]:
                    bracket.pop(-1)
                    continue
                else:
                    return False
        if len(bracket)== 0:
            return True
        else:
            return False