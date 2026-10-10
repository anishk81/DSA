class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()

        char_to_word = {}
        word_to_char = {}

        if len(pattern) != len(words):
            return False

        for i in range(len(pattern)):
            char1 = pattern[i]
            char2 = words[i]

            if char1 in char_to_word and char_to_word[char1] != char2:
                return False
            if char2 in word_to_char and word_to_char[char2] != char1:
                return False

            char_to_word[char1] = char2
            word_to_char[char2] = char1

        return True
