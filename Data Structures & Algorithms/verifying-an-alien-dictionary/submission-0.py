class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        char_order_map = {char: i for i, char in enumerate(order)}

        for i in range(1, len(words)):
            word1, word2 = words[i - 1], words[i]

            j = 0
            while j < min(len(word1), len(word2)):
                if char_order_map[word1[j]] > char_order_map[word2[j]]:
                    return False
                elif char_order_map[word1[j]] < char_order_map[word2[j]]:
                    break
                j += 1

            if j == min(len(word1), len(word2)) and len(word1) > len(word2):
                return False

        return True