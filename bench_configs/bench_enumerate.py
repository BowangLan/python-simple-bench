import random

# Enumeration - two methods
def iter_enumerate(xs):
    total = 0
    for i, x in enumerate(xs):
        total += i * x
    return total

def iter_range_index(xs):
    total = 0
    for i in range(len(xs)):
        total += i * xs[i]
    return total


def generate_params():
    random.seed(42)
    sizes = [1_000, 10_000, 100_000, 1_000_000]
    for size in sizes:
        yield [random.randint(1, 100) for _ in range(size)]

config = {
    "name": "enumerate",
    "params_generator": generate_params,
    "tests": [iter_enumerate, iter_range_index],
}
