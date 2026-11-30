class TimeMap:

    def __init__(self):
        self.key_map = {}


    def set(self, key: str, value: str, timestamp: int) -> None:
        self.key_map.setdefault(key, []).append((timestamp, value))


    def get(self, key: str, timestamp: int) -> str:
        if key not in self.key_map:
            return ""
        arr = self.key_map[key]
        left, right = 0, len(arr)
        while left < right:
            mid = (left + right) // 2
            current_timestamp = arr[mid][0]
            if current_timestamp > timestamp:
                right = mid
            else:
                left = mid + 1
        return "" if left == 0 else arr[left - 1][1]

