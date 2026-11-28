class Solution:
    def removeVowels(self, s: str) -> str:
        result = ""

        for char in s:
            if char not in {'a', 'e', 'i', 'o', 'u'}:
                result += char
        return result
