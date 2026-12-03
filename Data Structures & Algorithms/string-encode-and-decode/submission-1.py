class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''
        for i in strs:
            res += i + 'â'
        return res

    def decode(self, s: str) -> List[str]:
        parts = ''
        res = []
        for i in s:
            if i.isascii():
                parts += i
            else:
                res.append(parts)
                parts = ''
        return res
