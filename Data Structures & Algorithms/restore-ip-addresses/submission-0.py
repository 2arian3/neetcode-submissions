class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        ips = []


        def _backtrack(i: int, ip: list[str]):
            if i >= len(s):
                if len(ip) == 4:
                    ips.append(".".join(ip))
                return

            curr_ip = ""

            for j in range(i, min(i + 3, len(s))):
                curr_ip += s[j]

                if int(curr_ip) <= 255:
                    ip.append(curr_ip)
                    _backtrack(j + 1, ip)
                    ip.pop()

                if s[i] == "0":
                    break

        _backtrack(0, [])

        return ips