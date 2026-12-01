class StockSpanner:
    # keep a monotonic decreasing stack
    def __init__(self):
        self.l = []
        

    def next(self, price: int) -> int:
        count = 1
        while self.l and self.l[-1][0] <= price:
                _, previous_span = self.l.pop()
                count += previous_span
        self.l.append((price, count))
        return count
        



# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)