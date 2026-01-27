import random

# Filter positives - three methods
def filter_loop(xs):
    pos = []
    for x in xs:
        if x > 0:
            pos.append(x)
    return pos

def filter_comprehension(xs):
    return [x for x in xs if x > 0]

def filter_builtin(xs):
    return list(filter(lambda x: x > 0, xs))


def generate_params():
    random.seed(42)
    sizes = [10_000, 100_000, 1_000_000, 10_000_000]
    for size in sizes:
        yield [random.randint(-1000, 1000) for _ in range(size)]

config = {
    "name": "loop_if",
    "params_generator": generate_params,
    "tests": [filter_loop, filter_comprehension, filter_builtin],
}
