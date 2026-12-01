class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        max_start = max(item[0] for item in intervals)
        mp = [0] * (max_start +1)
        res = []
        item_temp = []
        next_blank_start = -1
        for item in intervals:
            mp[item[0]] = max(mp[item[0]],item[1]+1)

        for i in range(max_start + 1):
            if i == next_blank_start:
                
                item_temp.append(i-1)
                res.append(item_temp)
                item_temp = []

            if mp[i] != 0:
                if not item_temp:
                    item_temp.append(i)
                next_blank_start = max(next_blank_start,mp[i])
        if item_temp:
            item_temp.append(next_blank_start -1)
            res.append(item_temp)
        return res

