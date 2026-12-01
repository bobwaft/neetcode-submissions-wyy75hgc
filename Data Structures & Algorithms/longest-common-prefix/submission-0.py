class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""

        def indexEqual(i):
            comp = strs[0][i]
            for s in strs:
                if s[i] != comp:
                    return False
            return True

        i = 0

        while i < min([len(s) for s in strs]) and indexEqual(i):
            res += strs[0][i]
            i += 1
        return res