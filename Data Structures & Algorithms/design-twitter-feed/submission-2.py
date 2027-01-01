class Twitter:

    def __init__(self):
        self.tweets = {} # user_id : [followee_id], [tweets]
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.tweets:
            self.tweets[userId] = set(), []
        self.time += 1
        self.tweets[userId][1].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        if userId not in self.tweets:
            return []
        # make a new thing a return recent 10
        new_tweets = []
        for followee in self.tweets[userId][0]:
            new_tweets += self.tweets[followee][1]
        new_tweets += self.tweets[userId][1]
        new_tweets.sort(reverse = True)
        return [tweetId for _, tweetId in new_tweets[:10]]  # FIX
        
    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.tweets:
            self.tweets[followerId] = set(), []
        if followeeId not in self.tweets:
            self.tweets[followeeId] = set(), []
        self.tweets[followerId][0].add(followeeId)  

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.tweets:
            return
        self.tweets[followerId][0].discard(followeeId)
        
        
