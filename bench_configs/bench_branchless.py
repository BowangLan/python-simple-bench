import random

# Branchless vs Branchy code
def sum_positive_branchy(xs):
    total = 0
    for x in xs:
        if x > 0:
            total += x
    return total

def sum_positive_branchless_mult(xs):
    total = 0
    for x in xs:
        total += x * (x > 0)
    return total

def sum_positive_branchless_max(xs):
    total = 0
    for x in xs:
        total += max(x, 0)
    return total

def sum_positive_branchless_abs(xs):
    # (x + abs(x)) // 2 equals x if x > 0, else 0
    total = 0
    for x in xs:
        total += (x + abs(x)) // 2
    return total


def generate_params():
    random.seed(42)
    sizes = [10_000, 100_000, 1_000_000, 10_000_000]
    for size in sizes:
        # ~50% positive, ~50% negative (worst case for branch prediction)
        yield [random.randint(-1000, 1000) for _ in range(size)]

config = {
    "name": "branchless",
    "params_generator": generate_params,
    "tests": [sum_positive_branchy, sum_positive_branchless_mult, sum_positive_branchless_max, sum_positive_branchless_abs],
}
