from collections import deque

q = deque()
print(q)  # deque([])

q.append(10)
q.append(20)
q.append(30)
print(q)  # deque([10, 20, 30]) -> 10 is at the front, 30 is at the back