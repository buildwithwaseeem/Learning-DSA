class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class CLL:
    """Circular Singly Linked List (last node points back to head)."""

    def __init__(self):
        self.head = None

    def _last(self):
        cur = self.head
        while cur.next is not self.head:
            cur = cur.next
        return cur

    # ---------- insertion ----------
    def insert_at_beg(self, value):
        new = Node(value)
        if self.head is None:
            new.next = new
        else:
            last = self._last()
            new.next = self.head
            last.next = new
        self.head = new

    def insert_at_end(self, value):
        new = Node(value)
        if self.head is None:
            new.next = new
            self.head = new
            return
        last = self._last()
        last.next = new
        new.next = self.head

    def insert_after(self, x, value):
        if self.head is None:
            return False
        cur = self.head
        while True:
            if cur.data == x:
                cur.next = Node(value, cur.next)
                return True
            cur = cur.next
            if cur is self.head:
                return False

    # ---------- deletion ----------
    def delete(self, value):
        if self.head is None:
            return False
        if self.head.data == value:
            if self.head.next is self.head:
                self.head = None
            else:
                last = self._last()
                self.head = self.head.next
                last.next = self.head
            return True
        prev, cur = self.head, self.head.next
        while cur is not self.head:
            if cur.data == value:
                prev.next = cur.next
                return True
            prev, cur = cur, cur.next
        return False

    # ---------- traversal ----------
    def to_list(self):
        if self.head is None:
            return []
        out, cur = [], self.head
        while True:
            out.append(cur.data)
            cur = cur.next
            if cur is self.head:
                return out

    def print_cll(self):
        if self.head is None:
            print("Empty list")
            return
        print(" -> ".join(map(str, self.to_list())) + f" -> (back to {self.head.data})")


if __name__ == "__main__":
    obj = CLL()
    obj.insert_at_end(10)
    obj.insert_at_end(20)
    obj.insert_at_end(30)
    obj.insert_at_beg(5)
    obj.insert_after(20, 25)
    obj.print_cll()
    obj.delete(5);  obj.print_cll()
    obj.delete(25); obj.print_cll()
    obj.delete(30); obj.print_cll()