class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals)
        output = []
        output.append(intervals[0])
        for i in intervals[1:]:
            last_out = output[-1]
            if i[0]>= last_out[0] and i[0]<=last_out[1]:
                # print('i',i)
                # print('last out ', last_out)
                output[-1] = [min(i[0],last_out[0]),max(i[1],last_out[1])]
            else:
                output.append(i)
        return output
            