class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        s_intervals = sorted(intervals, key= lambda x : x[0])
        merged = []
        for i in range(len(intervals)):
            if not merged:
                merged.append(s_intervals[i])
            else:
                if (merged[-1][1] >= s_intervals[i][0]):
                    merged[-1][1] =max(s_intervals[i][1], merged[-1][1])
                else:
                    merged.append(s_intervals[i])
        return merged
