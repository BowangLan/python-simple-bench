import random

# Predictable vs Random branching - branch prediction effects
def count_branch_99(xs):
    """99% branch taken (threshold 990)"""
    count = 0
    for x in xs:
        if x < 990:
            count += 1
    return count

def count_branch_90(xs):
    """90% branch taken (threshold 900)"""
    count = 0
    for x in xs:
        if x < 900:
            count += 1
    return count

def count_branch_75(xs):
    """75% branch taken (threshold 750)"""
    count = 0
    for x in xs:
        if x < 750:
            count += 1
    return count

def count_branch_50(xs):
    """50% branch taken (threshold 500)"""
    count = 0
    for x in xs:
        if x < 500:
            count += 1
    return count


def generate_params():
    random.seed(42)
    sizes = [100_000, 1_000_000, 10_000_000]
    for size in sizes:
        # Generate data from 0-999
        yield [random.randint(0, 999) for _ in range(size)]

config = {
    "name": "branch_probability",
    "params_generator": generate_params,
    "tests": [count_branch_99, count_branch_90, count_branch_75, count_branch_50],
}
