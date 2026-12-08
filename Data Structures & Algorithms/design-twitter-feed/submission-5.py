class Twitter:
    FEED_CAP = 10

    def __init__(self):
        self.curr_time = 0
        self.users_following_set = defaultdict(set)
        self.users_tweets = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.users_tweets[userId].append((self.curr_time, tweetId))
        self.curr_time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        users = self.users_following_set[userId] | {userId}

        feed = []
        max_heap = []
        
        for user_id in users:
            tweets = self.users_tweets[user_id]

            if tweets:
                i = len(tweets) - 1
                time, tweet_id = tweets[i]
                heapq.heappush(max_heap, (-time, i, tweet_id, user_id))

        while max_heap and len(feed) < Twitter.FEED_CAP:
            _, i, tweet_id, user_id = heapq.heappop(max_heap)
            feed.append(tweet_id)

            if i > 0:
                time, tweet_id = self.users_tweets[user_id][i - 1]
                heapq.heappush(max_heap, (-time, i - 1, tweet_id, user_id))
        
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.users_following_set[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.users_following_set[followerId]:
            self.users_following_set[followerId].remove(followeeId)
