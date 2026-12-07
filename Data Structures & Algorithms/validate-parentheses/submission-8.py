class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        n = len(s)
        if n % 2 != 0:
            return False
        
        pair = defaultdict(str)
        pair[")"] = "("
        pair["]"] = "["
        pair["}"] = "{"

        for i in s:
            if i in pair.values():
                stack.append(i)
            if i in pair.keys():
                if not stack or pair[i] != stack.pop():
                    return False
        return not stack