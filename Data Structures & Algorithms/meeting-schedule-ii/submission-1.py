"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals) == 0:
            return 0
        max_start = max(item.start for item in intervals)
        mp = {k:[] for k in range(max_start+1)}
        for item in intervals:
            mp[item.start].append(item.end)
        res = 0
        temp_room = 0
        end_time = []
        for i in range(max_start+1):
            if i in end_time:
                end_time = [k for k in end_time if k !=i]
            if len(mp[i])>0:
                end_time += mp[i]
                res = max(res,len(end_time))
        
        return res
