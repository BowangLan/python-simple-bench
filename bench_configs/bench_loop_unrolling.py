import random

# Loop unrolling - fewer branch instructions
def sum_normal(xs):
    total = 0
    for x in xs:
        total += x
    return total

def sum_unrolled_2(xs):
    total = 0
    n = len(xs)
    i = 0
    while i + 1 < n:
        total += xs[i] + xs[i + 1]
        i += 2
    while i < n:
        total += xs[i]
        i += 1
    return total

def sum_unrolled_4(xs):
    total = 0
    n = len(xs)
    i = 0
    while i + 3 < n:
        total += xs[i] + xs[i + 1] + xs[i + 2] + xs[i + 3]
        i += 4
    while i < n:
        total += xs[i]
        i += 1
    return total

def sum_unrolled_8(xs):
    total = 0
    n = len(xs)
    i = 0
    while i + 7 < n:
        total += xs[i] + xs[i + 1] + xs[i + 2] + xs[i + 3] + xs[i + 4] + xs[i + 5] + xs[i + 6] + xs[i + 7]
        i += 8
    while i < n:
        total += xs[i]
        i += 1
    return total

def sum_builtin(xs):
    return sum(xs)


def generate_params():
    random.seed(42)
    sizes = [10_000, 100_000, 1_000_000, 10_000_000]
    for size in sizes:
        yield [random.randint(1, 100) for _ in range(size)]

config = {
    "name": "loop_unrolling",
    "params_generator": generate_params,
    "tests": [sum_normal, sum_unrolled_2, sum_unrolled_4, sum_unrolled_8, sum_builtin],
}
