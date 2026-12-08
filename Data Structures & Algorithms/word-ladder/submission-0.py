class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        words = set(wordList + [beginWord])

        if endWord not in words:
            return 0

        pattern_map = defaultdict(list)

        for word in words:
            for i in range(len(word)):
                pattern = word[:i] + "#" + word[i+1:]
                pattern_map[pattern].append(word)
        
        steps = 1
        q = deque([beginWord])
        visited = set([beginWord])

        while q:
            for _ in range(len(q)):
                word = q.popleft()
                for j in range(len(word)):
                    pattern = word[:j] + "#" + word[j+1:]         
                    for res_word in pattern_map[pattern]:
                        if res_word == word or res_word in visited:
                            continue
                        
                        visited.add(res_word)
                        if res_word == endWord:
                            return steps + 1
                        q.append(res_word)
            steps += 1


        return 0