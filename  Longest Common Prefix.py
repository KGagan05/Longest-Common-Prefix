class Solution:
    def longestCommonPrefix(self, strs):
        if not strs:
            return ""

        for i in range(len(strs[0])):   # iterate characters of first string
            char = strs[0][i]

            for s in strs:
                # check mismatch or string end
                if i >= len(s) or s[i] != char:
                    return strs[0][:i]

        return strs[0]