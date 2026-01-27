import random

# Deduplication - three methods
def dedup_set(xs):
    return list(set(xs))

def dedup_dict(xs):
    return list(dict.fromkeys(xs))

def dedup_loop(xs):
    seen = set()
    result = []
    for x in xs:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result


def generate_params():
    random.seed(42)
    sizes = [1_000, 10_000, 100_000, 1_000_000]
    for size in sizes:
        # Create data with ~50% duplicates
        yield [random.randint(0, size // 2) for _ in range(size)]

config = {
    "name": "dedup",
    "params_generator": generate_params,
    "tests": [dedup_set, dedup_dict, dedup_loop],
}
