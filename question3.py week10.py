# Think about it:
# 1. Why does a linear (non-circular) array queue waste space after many orders have been served?
#    Because front and rear only move forward. Once rear reaches the end of the array, no new items can be
#    added even if the slots at the beginning were freed by dequeued (served) orders.
# 2. Write count() with a single formula using front, rear and n (no loop).
#    return (self.rear - self.front + self.n) % self.n


class OrderBoard:
    def __init__(self, n):
        self.n = n
        self.slots = [None] * n
        self.front = 0
        self.rear = 0

    def place_order(self, order):
        if self.front == (self.rear + 1) % self.n:  # Dolu kontrolü
            print(f"Board full order {order} rejected")
            print(f"front={self.front} rear={self.rear}")
            return False
        self.rear = (self.rear + 1) % self.n
        self.slots[self.rear] = order
        print(f"front={self.front} rear={self.rear}")
        return True

    def serve_next(self):
        if self.front == self.rear:  # Boş kontrolü
            print("No orders")
            print(f"front={self.front} rear={self.rear}")
            return None
        self.front = (self.front + 1) % self.n
        order = self.slots[self.front]
        self.slots[self.front] = None
        print(f"front={self.front} rear={self.rear}")
        return order

    def peek_next(self):
        if self.front == self.rear:
            print(f"front={self.front} rear={self.rear}")
            return None
        print(f"front={self.front} rear={self.rear}")
        return self.slots[(self.front + 1) % self.n]

    def count(self):
        print(f"front={self.front} rear={self.rear}")
        return (self.rear - self.front + self.n) % self.n

    def show_board(self):
        result = []
        idx = self.front
        while idx != self.rear:
            idx = (idx + 1) % self.n
            result.append(self.slots[idx])
        print(f"front={self.front} rear={self.rear}")
        return result


# --- Example Run & Extra Tests ---
if __name__ == "__main__":
    b = OrderBoard(4)
    b.place_order("Latte")      # front=0 rear=1
    b.place_order("Tea")        # front=0 rear=2
    b.place_order("Mocha")      # front=0 rear=3
    b.place_order("Espresso")   # Board full order Espresso rejected
    print(b.serve_next())       # Latte (front=1 rear=3)
    b.place_order("Espresso")   # front=1 rear=0 (wrapped around!)
    print(b.show_board())       # ['Tea', 'Mocha', 'Espresso']
    print(b.count())            # 3

    # Extra edge-case tests
    print(b.peek_next())        # Tea
    b.serve_next()              # Tea
    b.serve_next()              # Mocha
    b.serve_next()              # Espresso
    print(b.serve_next())       # No orders -> None