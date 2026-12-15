class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        sorted_intervals = sorted(intervals, key=lambda x:x[0])

        curr_start = sorted_intervals[0][0]
        curr_end = sorted_intervals[0][1]
        result = []

        for i in range(1, len(sorted_intervals)):
            if sorted_intervals[i][1] <= curr_end: # if current block is covered, skip
                continue
            elif sorted_intervals[i][0] <= curr_end: # if current block is overlapping, update end time
                curr_end = sorted_intervals[i][1]
            else: # if we have a new block
                result.append([curr_start, curr_end])
                curr_start, curr_end = sorted_intervals[i][0], sorted_intervals[i][1]
        
        result.append([curr_start, curr_end]) # add final block
        return result