class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        start = "0000"
        deadends = set(deadends)

        if target in deadends or start in deadends:
            return -1

        queue = deque([(start, 0)])
        visited = set([start])

        while queue:
            comb, steps = queue.popleft()

            for i in range(4):
                for j in {1, -1}:
                    new_digit = (j + int(comb[i])) % 10
                    new_comb = comb[:i] + str(new_digit) + comb[i+1:]

                    if new_comb in visited or new_comb in deadends:
                        continue

                    if new_comb == target:
                        return steps + 1

                    visited.add(new_comb)
                    queue.append((new_comb, steps + 1))

        return -1