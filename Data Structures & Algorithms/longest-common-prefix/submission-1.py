class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        longest_prefix = ""
        for char in strs[0]:
            for str in strs:
                if longest_prefix + char != str[0:len(longest_prefix)+1]:
                    return longest_prefix
            longest_prefix += char
        return longest_prefix