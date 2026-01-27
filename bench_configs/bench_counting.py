import random
from collections import Counter, defaultdict

# Counting - three methods
def count_counter(xs):
    return Counter(xs)

def count_defaultdict(xs):
    counts = defaultdict(int)
    for x in xs:
        counts[x] += 1
    return counts

def count_manual(xs):
    counts = {}
    for x in xs:
        counts[x] = counts.get(x, 0) + 1
    return counts


def generate_params():
    random.seed(42)
    sizes = [1_000, 10_000, 100_000, 1_000_000]
    for size in sizes:
        # Create data with varying cardinality (~10% unique values)
        yield [random.randint(0, size // 10) for _ in range(size)]

config = {
    "name": "counting",
    "params_generator": generate_params,
    "tests": [count_counter, count_defaultdict, count_manual],
}
