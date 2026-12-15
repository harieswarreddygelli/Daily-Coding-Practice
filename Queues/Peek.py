from collections import deque

q = deque()
print(q)  # deque([])

q.append(10)
q.append(20)
q.append(30)
print(q)  # deque([10, 20, 30]) -> 10 is at the front, 30 is at the back

if q:
    first = q.popleft()
    print(first)  # 10
    print(q)      # deque([20, 30])
    
# Peek
if q:
    front = q[0]
    print(front)  # 20
    print(q)      # deque([20, 30]) -> unchanged