import random

# Sorted vs Unsorted - branch prediction effects
def sum_above_threshold_sorted(data_sorted, data_unsorted, threshold):
    total = 0
    for x in data_sorted:
        if x > threshold:
            total += x
    return total

def sum_above_threshold_unsorted(data_sorted, data_unsorted, threshold):
    total = 0
    for x in data_unsorted:
        if x > threshold:
            total += x
    return total


def generate_params():
    random.seed(42)
    sizes = [10_000, 100_000, 1_000_000, 10_000_000]
    threshold = 128  # ~50% of values pass
    for size in sizes:
        data_unsorted = [random.randint(0, 255) for _ in range(size)]
        data_sorted = sorted(data_unsorted)
        yield data_sorted, data_unsorted, threshold

config = {
    "name": "sorted_vs_unsorted",
    "params_generator": generate_params,
    "tests": [sum_above_threshold_sorted, sum_above_threshold_unsorted],
}
