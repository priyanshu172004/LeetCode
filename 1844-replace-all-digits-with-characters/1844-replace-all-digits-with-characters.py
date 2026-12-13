class Solution:
    def replaceDigits(self, s: str) -> str:
        new_str = ""
        for i in range(0, len(s), 2):
            new_str += s[i]
            if i + 1 < len(s):
                new_str += self.shift(s[i], s[i + 1])
        return new_str

    def shift(self, char: str, digit: str) -> str:
        return chr(ord(char) + int(digit))   