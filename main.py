import time

class RateLimiter:
    def __init__(self, limit, interval):
        self.limit = limit
        self.interval = interval
        self.tokens = limit
        self.last = time.time()

    def allow(self):
        now = time.time()
        self.tokens += (now - self.last) * (self.limit / self.interval)

        if self.tokens > self.limit:
            self.tokens = self.limit

        self.last = now

        if self.tokens >= 1:
            self.tokens -= 1
            return True

        return False

limiter = RateLimiter(5, 10)

for i in range(10):
    print(limiter.allow())
