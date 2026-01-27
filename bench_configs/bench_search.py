import random
import bisect

# Binary search vs Linear search - branch prediction in search
def linear_search(data, targets):
    results = []
    for target in targets:
        found = -1
        for i, x in enumerate(data):
            if x == target:
                found = i
                break
        results.append(found)
    return results

def binary_search(data, targets):
    results = []
    for target in targets:
        lo, hi = 0, len(data) - 1
        found = -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if data[mid] == target:
                found = mid
                break
            elif data[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1
        results.append(found)
    return results

def binary_search_bisect(data, targets):
    results = []
    for target in targets:
        i = bisect.bisect_left(data, target)
        if i < len(data) and data[i] == target:
            results.append(i)
        else:
            results.append(-1)
    return results


def generate_params():
    random.seed(42)
    # Use small to medium sizes where all methods can be compared
    sizes = [64, 256, 1_000, 10_000]
    for size in sizes:
        data = sorted(random.sample(range(size * 10), size))
        targets = [random.choice(data) for _ in range(100)]
        yield data, targets

config = {
    "name": "search",
    "params_generator": generate_params,
    "tests": [linear_search, binary_search, binary_search_bisect],
}
