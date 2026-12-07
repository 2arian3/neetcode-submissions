class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        def _get_char_index(c: str) -> int:
            if "a" <= c <= "z":
                return ord(c) - ord("a")
            
            return 26 + ord(c) - ord("A")

        s_count, t_count = [0 for _ in range(52)], [0 for _ in range(52)]
        need, have = 0, 0

        for char in t:
            char_index = _get_char_index(char)
            if t_count[char_index] == 0:
                need += 1
            t_count[char_index] += 1

        
        min_start, min_len = 0, float('inf')
        l, r = 0, 0

        while r < len(s):
            char_index = _get_char_index(s[r])
            s_count[char_index] += 1

            if s_count[char_index] == t_count[char_index]:
                have += 1

            while need == have and l <= r:
                if r - l + 1 < min_len:
                    min_len = r - l + 1
                    min_start = l

                char_index = _get_char_index(s[l])
                if s_count[char_index] == t_count[char_index]:
                    have -= 1
                s_count[char_index] -= 1
                l += 1
            
            r += 1

        return s[min_start:min_start + min_len] if min_len != float('inf') else ""
