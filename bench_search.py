import random
import timeit
import bisect

# Binary search vs Linear search - branch prediction in search
def linear_search(xs, target):
    for i, x in enumerate(xs):
        if x == target:
            return i
    return -1

def binary_search(xs, target):
    lo, hi = 0, len(xs) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if xs[mid] == target:
            return mid
        elif xs[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

def binary_search_bisect(xs, target):
    i = bisect.bisect_left(xs, target)
    if i < len(xs) and xs[i] == target:
        return i
    return -1


def main():
    random.seed(42)

    print("Search Algorithms: Branch Prediction Effects")
    print("=" * 60)
    print()

    # Part 1: Small arrays where linear might win
    print("Part 1: Small Arrays (linear search may win)")
    print("-" * 40)

    small_sizes = [8, 16, 32, 64, 128]
    for size in small_sizes:
        data = sorted(random.sample(range(size * 10), size))
        targets = [random.choice(data) for _ in range(1000)]

        number = 1000
        repeat = 5

        times_linear = timeit.repeat(lambda: [linear_search(data, t) for t in targets], number=number, repeat=repeat)
        times_binary = timeit.repeat(lambda: [binary_search(data, t) for t in targets], number=number, repeat=repeat)
        times_bisect = timeit.repeat(lambda: [binary_search_bisect(data, t) for t in targets], number=number, repeat=repeat)

        best_linear = min(times_linear) / number * 1000
        best_binary = min(times_binary) / number * 1000
        best_bisect = min(times_bisect) / number * 1000

        winner = "linear" if best_linear <= min(best_binary, best_bisect) else ("binary" if best_binary <= best_bisect else "bisect")

        print(f"  Size {size:>3}: linear={best_linear:>6.3f}ms  binary={best_binary:>6.3f}ms  bisect={best_bisect:>6.3f}ms  -> {winner}")

    # Part 2: Large arrays where binary wins
    print()
    print("Part 2: Large Arrays (binary search wins)")
    print("-" * 40)

    large_sizes = [1_000, 10_000, 100_000, 1_000_000]
    for size in large_sizes:
        data = sorted(random.sample(range(size * 10), size))
        targets = [random.choice(data) for _ in range(100)]

        number = 100 if size <= 10_000 else 10
        repeat = 5

        # Only time binary searches for large arrays (linear too slow)
        times_binary = timeit.repeat(lambda: [binary_search(data, t) for t in targets], number=number, repeat=repeat)
        times_bisect = timeit.repeat(lambda: [binary_search_bisect(data, t) for t in targets], number=number, repeat=repeat)

        best_binary = min(times_binary) / number * 1000
        best_bisect = min(times_bisect) / number * 1000

        if size <= 10_000:
            times_linear = timeit.repeat(lambda: [linear_search(data, t) for t in targets], number=number, repeat=repeat)
            best_linear = min(times_linear) / number * 1000
            print(f"  Size {size:>10,}: linear={best_linear:>8.3f}ms  binary={best_binary:>6.3f}ms  bisect={best_bisect:>6.3f}ms")
        else:
            print(f"  Size {size:>10,}: linear=N/A (too slow)  binary={best_binary:>6.3f}ms  bisect={best_bisect:>6.3f}ms")

    # Conclusion
    print()
    print("=" * 60)
    print("CONCLUSION")
    print("=" * 60)
    print("\nBinary search has O(log n) but unpredictable branches (~50% each way).")
    print("Linear search has O(n) but predictable branches (mostly 'not found').")
    print("For small arrays, linear search can win due to better branch prediction")
    print("and cache locality. Crossover point is typically 32-128 elements.")


if __name__ == "__main__":
    main()
