class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adjs: dict[str, set[str]] = {}

        for word in words:
            for c in word:
                adjs[c] = set()

        for i in range(1, len(words)):
            word1, word2 = words[i - 1], words[i]
            min_length = min(len(word1), len(word2))

            if len(word1) > len(word2) and word1[:min_length] == word2[:min_length]:
                return ""
            
            curr_i = 0
            while curr_i < min_length:
                if word1[curr_i] != word2[curr_i]:
                    adjs[word1[curr_i]].add(word2[curr_i])
                    break
                curr_i += 1

        state = {char: 0 for char in adjs}
        alphabet = []

        def _dfs(char: str) -> bool:
            if state[char] == 1:
                return True

            if state[char] == 2:
                return False

            state[char] = 1

            for nei in adjs[char]:
                if _dfs(nei):
                    return True

            state[char] = 2
            alphabet.append(char)

            return False

        for char in adjs:
            if state[char] == 0 and _dfs(char):
                return ""

        return "".join(reversed(alphabet))