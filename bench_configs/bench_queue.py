import random
from collections import deque

# Queue operations - two methods
def queue_list(operations):
    q = []
    result = []
    for op, val in operations:
        if op == 'push':
            q.append(val)
        else:  # pop
            if q:
                result.append(q.pop(0))
    return result

def queue_deque(operations):
    q = deque()
    result = []
    for op, val in operations:
        if op == 'push':
            q.append(val)
        else:  # pop
            if q:
                result.append(q.popleft())
    return result


def generate_params():
    random.seed(42)
    sizes = [1_000, 5_000, 10_000, 50_000]
    for size in sizes:
        # Generate mixed push/pop operations (60% push, 40% pop)
        operations = []
        for i in range(size):
            if random.random() < 0.6:
                operations.append(('push', i))
            else:
                operations.append(('pop', None))
        yield operations

config = {
    "name": "queue",
    "params_generator": generate_params,
    "tests": [queue_list, queue_deque],
}
