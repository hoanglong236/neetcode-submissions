class TimeMap:

    def __init__(self):
        self.key_map = {}
        self.timestamp_map = {}


    def set(self, key: str, value: str, timestamp: int) -> None:
        self.key_map.setdefault(key, []).append(timestamp)
        self.timestamp_map[(key, timestamp)] = value


    def get(self, key: str, timestamp: int) -> str:
        if key not in self.key_map:
            return ""
        timestamps = self.key_map[key]
        left, right = 0, len(timestamps)
        while left < right:
            mid = (left + right) // 2
            if timestamps[mid] > timestamp:
                right = mid
            else:
                left = mid + 1
        left -= 1
        return "" if left < 0 else self.timestamp_map[(key, timestamps[left])]

