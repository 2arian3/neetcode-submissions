class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        emails_graph = defaultdict(lambda: list())

        for account in accounts:
            name, emails = account[0], account[1:]
            prev = None
            for email in emails:
                if prev:
                    emails_graph[prev].append(email)
                    emails_graph[email].append(prev)
                prev = email

        result = []
        processed_emails = set()
        
        def _dfs(email: str, visited: set[str]):
            processed_emails.add(email)
            visited.add(email)

            for e in emails_graph[email]:
                if e not in processed_emails:
                    _dfs(e, visited)

        for account in accounts:
            name, email = account[0], account[1]
            if email not in processed_emails:
                visited = set()
                _dfs(email, visited)
                result.append([name] + sorted(list(visited)))


        return result