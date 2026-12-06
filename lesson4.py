#1. stack
def is_valid(s: str) -> bool:
    mapping = {")" : "(", "}": "{", "]": "["}
    stack = []
    for char in s:
        if char in mapping:
            top_element = stack.pop() if stack else "#"
            if mapping[char] != top_element:
                return False
        else:
            stack.append(char)
    return not stack
print(is_valid("()[}"))

#2. Queue
class MyQueue:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []
    def push(self, x: int) -> None:
        self.in_stack.append(x)
    def pop(self) -> int:
        self._move()
        return self.out_stack.pop()
    def peek(self) -> int:
        self._move()
        return self.out_stack[-1]
    def empty(self) -> bool:
        return not self.in_stack and not self.out_stack
    def _move(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
q = MyQueue()
q.push(1)
q.push(2)
print("Peek:", q.peek())
print("Pop:", q.pop())
print("Empty:", q.empty())
print("Pop:", q.pop())
print("Empty:", q.empty())

# Linked List
class Node:
    def __init__(self, data = None, next = None):
        self.data = data
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None

    def print(self):
        if self.head is None:
            print("List is Empty")
        llstr = ''
        itr = self.head
        while itr:
            llstr += str(itr.data) + "--->"
            itr = itr.next
        print(llstr)

    def get_length(self):
        count = 0
        itr = self.head
        while itr:
            count += 1
            itr = itr.next
        return count
    
    def insert_at_beginning(self, data):
        node = Node(data, self.head)
        self.head= node

    def insert_at_end(self, data):
        if self.head is None:
            self.head = Node(data)
            return
        itr = self.head
        while itr.next:
            itr = itr.next
        itr.next = Node(data)

    def insert_at(self, index, data):
        if index < 0 or index >= self.get_length():
            raise Exception("Invalid Index")
        if index == 0:
            self.insert_at_beginning(data)
        count = 0
        itr = self.head
        while itr:
            if count == index - 1:
                node = Node(data, itr.next)
                itr.next = node
                break
            count += 1
            itr = itr.next

    def remove_at(self, index):
        if index < 0 or index >= self.get_length():
            raise Exception("Invalid Index")
        if index == 0:
            self.head = self.head.next
            return
        count = 0
        itr = self.head
        while itr.next:
            if count == index - 1:
                itr.next = itr.next.next
                break
            count += 1
            itr = itr.next

    def insert_values(self, data_list):
        self.head = None
        for data in data_list:
            self.insert_at_end(data)

    def insert_after_value(self, data_after, data_to_insert):
        if self.head is None:
            raise Exception("List is Empty")
        itr = self.head
        while itr:
            if itr.data == data_after:
                node = Node(data_to_insert, itr.next)
                itr.next = node
                return 
            itr = itr.next
        raise ValueError("Data Not Found")

    def remove_by_value(self, data):
        if self.head is None:
            raise Exception("List is Empty")
        if self.head.data == data:
            self.head = self.head.next
            return
        itr = self.head
        while itr.next:
            if itr.next.data == data:
                itr.next = itr.next.next
                return 
            itr = itr.next
        raise ValueError("Data Not Found")

    def reverse(self):
        prev = None
        curr = self.head

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        self.head = prev

    # Dummy node trick
    def remove_elements(self, target_data):
        dummy = Node(None, self.head)
        itr = dummy
        while itr.next:
            if itr.next.data == target_data:
                itr.next = itr.next.next
            else:
                itr = itr.next
        return dummy.next

    # Floyds Cycle Detection
    def has_cycle(self):
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False

    # Find the Middle Node
    def find_middle(self):
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    # Merge Two sorted lists
    def merge_two_lists(self, list1, list2):
        dummy = Node()
        itr = dummy
        while list1 and list2:
            if list1.data <= list2.data:
                itr.next = list1
                list1 = list1.next
            else:
                itr.next = list2
                list2 = list2.next
            itr = itr.next
        itr.next = list1 if list1 else list2
        return dummy.next

if __name__ == '__main__':
    ll = LinkedList()
    ll.insert_values([1, 2, 3, 4])
    
    print("Before reverse:")
    ll.print()
    
    ll.reverse()
    
    print("After reverse:")
    ll.print()
    
    print("\n--- Testing Linked List Concepts ---")

    # 1. Dummy Node (Remove Elements)
    ll2 = LinkedList()
    ll2.insert_values([1, 2, 6, 3, 4, 5, 6])
    ll2.head = ll2.remove_elements(6)
    print("Remove 6s: ", end="")
    ll2.print() # Expected: 1 -> 2 -> 3 -> 4 -> 5 -> 

    # 2. Floyd's Cycle
    ll3 = LinkedList()
    ll3.insert_values([1, 2, 3])
    print("Has Cycle before loop:", ll3.has_cycle()) # Expected: False
    # Manually create a cycle: tail points to head
    itr = ll3.head
    while itr.next:
        itr = itr.next
    itr.next = ll3.head 
    print("Has Cycle after loop:", ll3.has_cycle())  # Expected: True

    # 3. Find Middle
    ll4 = LinkedList()
    ll4.insert_values([1, 2, 3, 4, 5])
    print("Middle of [1,2,3,4,5]:", ll4.find_middle().data) # Expected: 3

    # 4. Merge Two Sorted Lists
    l1 = Node(1, Node(2, Node(4)))
    l2 = Node(1, Node(3, Node(4)))
    merged_head = LinkedList().merge_two_lists(l1, l2)
    
    print("Merged: ", end="")
    itr = merged_head
    while itr:
        print(itr.data, end=" -> ")
        itr = itr.next
    print("None") # Expected: 1 -> 1 -> 2 -> 3 -> 4 -> 4 -> None
    
    

    




        
    
