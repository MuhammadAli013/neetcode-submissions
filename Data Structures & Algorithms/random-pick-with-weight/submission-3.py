from bisect import bisect_right
class Solution:

    # def __init__(self, w: List[int]):
    #     self.w = w
    #     self.total = sum(w) # I need it to get the
    #     # first random value
        

    # def pickIndex(self) -> int:
    #     value = random.random()*self.total
    #     cur_sum = 0
    #     for i in range(len(self.w)):
    #         cur_sum = cur_sum + self.w[i]

    #         if cur_sum > value:
    #             return i


    def __init__(self, w: list[int]):
        self.w = w
        # self.sum = sum(w)
        self.running_total = []# [0]
        temp_sum = 0
        for i in self.w:
            temp_sum = temp_sum + i
            self.running_total.append(temp_sum)
        self.sum = self.running_total[-1]
        

    def pickIndex(self) -> int:
        value = self.sum*random.random()
        # for i in range(len(self.running_total)):
        #     if self.running_total[i] > value:
        #         return i
        return bisect_right(self.running_total,value)
# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()