import random

# Short-circuit evaluation order
def check_cheap(x):
    return x > 0

def check_expensive(x):
    # Simulate more expensive check
    return sum(range(10)) > 0 and x % 2 == 0

def eval_cheap_first_and(xs):
    count = 0
    for x in xs:
        if check_cheap(x) and check_expensive(x):
            count += 1
    return count

def eval_expensive_first_and(xs):
    count = 0
    for x in xs:
        if check_expensive(x) and check_cheap(x):
            count += 1
    return count

def eval_cheap_first_or(xs):
    count = 0
    for x in xs:
        if check_cheap(x) or check_expensive(x):
            count += 1
    return count

def eval_expensive_first_or(xs):
    count = 0
    for x in xs:
        if check_expensive(x) or check_cheap(x):
            count += 1
    return count


def generate_params():
    random.seed(42)
    sizes = [1_000, 10_000, 100_000]
    for size in sizes:
        # ~50% positive (cheap check fails for negatives)
        yield [random.randint(-100, 100) for _ in range(size)]

config = {
    "name": "short_circuit",
    "params_generator": generate_params,
    "tests": [eval_cheap_first_and, eval_expensive_first_and, eval_cheap_first_or, eval_expensive_first_or],
}
