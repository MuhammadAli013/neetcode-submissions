class Twitter:

    def __init__(self):
        self.users = {}
        self.tweetmap = []

    def postTweet(self, userId: int, tweetId: int) -> None:
        # create
        if userId not in self.users:
            self.users[userId]={
                'follower':set([userId]),
                'followee':set([userId])
                }
        self.tweetmap.append({'userId':userId,'tweetId':tweetId})

    def getNewsFeed(self, userId: int) -> List[int]:
        # create
        if userId not in self.users:
            self.users[userId]={
                'follower':set([userId]),
                'followee':set([userId])
                }
        
        followee_set = self.users[userId]['followee']
        len_tweet_map = len(self.tweetmap)
        tweet_page =[]
        count = 0
        for i in range(len_tweet_map-1,-1,-1):
            if self.tweetmap[i]['userId'] in followee_set:
                # print(self.tweetmap[i])
                tweet_page.append(self.tweetmap[i]['tweetId'])

                count = count + 1
                if count == 10:
                    break
            
        return tweet_page
        

    def follow(self, followerId: int, followeeId: int) -> None:
        # create
        # follower is the main person
        if followerId not in self.users:
            self.users[followerId]={
                'follower':set([followerId]),
                'followee':set([followerId])
                }
        if followeeId not in self.users:
            self.users[followeeId]={
                'follower':set([followeeId]),
                'followee':set([followeeId])
                }
        
        self.users[followeeId]['follower'].add(followerId)
        self.users[followerId]['followee'].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.users:
            self.users[followerId]={
                'follower':set([followerId]),
                'followee':set([followerId])
                }
        if followeeId not in self.users:
            self.users[followeeId]={
                'follower':set([followeeId]),
                'followee':set([followeeId])
                }
        if followeeId in self.users[followerId]['followee']:
            self.users[followerId]['followee'].remove(followeeId)
        if followerId in self.users[followeeId]['follower']:
            self.users[followeeId]['follower'].remove(followerId)

        # print(follwerId,followeeId)
        
