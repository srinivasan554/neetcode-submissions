class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        
        if key not in self.store:
            return ""

        entries = self.store[key]

        left ,right = 0,len(entries) - 1

        res = ""

        while left <= right:
            
            mid = left + (right - left)//2

            if entries[mid][1] <= timestamp:
                res = entries[mid][0]
                left = mid + 1

            else:
                right = mid - 1

        return res
