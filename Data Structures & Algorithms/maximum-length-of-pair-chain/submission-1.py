class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:
        pairs = sorted(pairs,key=lambda k: k[1])

        output = []
        output.append(pairs[0])

        for i in range(1,len(pairs)):
            last_out = output[-1]
            print(last_out)
            cur = pairs[i]
            if cur[0]>last_out[1]:
                output.append(cur)
        return len(output)
