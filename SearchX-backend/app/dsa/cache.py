import time

class TTLCache:
    """Hash-map based in-memory cache with time-to-live expiration."""
    def __init__(self, ttl_seconds=300, max_items=100):
        self.ttl = ttl_seconds
        self.max_items = max_items
        self.data = {}

    def get(self, key):
        item = self.data.get(key)
        if item is None:
            return None
        expires_at, value = item
        if time.time() >= expires_at:
            del self.data[key]
            return None
        return value

    def set(self, key, value):
        if len(self.data) >= self.max_items and key not in self.data:
            oldest_key = min(self.data, key=lambda k: self.data[k][0])
            del self.data[oldest_key]
        self.data[key] = (time.time() + self.ttl, value)
