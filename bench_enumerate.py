import random
import timeit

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


def main():
    random.seed(42)
    sizes = [1_000, 10_000, 100_000, 1_000_000]

    methods = ["enumerate()", "range(len()) + index"]
    total_times = {m: 0.0 for m in methods}
    wins = {m: 0 for m in methods}

    for size in sizes:
        data = [random.randint(1, 100) for _ in range(size)]

        # Verify both produce same result
        assert iter_enumerate(data) == iter_range_index(data)

        number = 1000 if size <= 10_000 else (100 if size <= 100_000 else 10)
        repeat = 5

        times_enum = timeit.repeat(lambda: iter_enumerate(data), number=number, repeat=repeat)
        times_range = timeit.repeat(lambda: iter_range_index(data), number=number, repeat=repeat)

        best_enum = min(times_enum) / number * 1000
        best_range = min(times_range) / number * 1000

        results = {
            "enumerate()": best_enum,
            "range(len()) + index": best_range,
        }

        for m, t in results.items():
            total_times[m] += t

        winner = min(results, key=results.get)
        wins[winner] += 1

        print(f"Size: {size:>10,}")
        print(f"  for i, x in enumerate(xs)  {best_enum:>8.4f} ms")
        print(f"  for i in range(len(xs))    {best_range:>8.4f} ms")
        print()

    # Conclusion & Ranking
    print("=" * 50)
    print("CONCLUSION & RANKING")
    print("=" * 50)

    ranked = sorted(total_times.items(), key=lambda x: x[1])
    print("\nBy total time (lower is better):")
    for rank, (method, total) in enumerate(ranked, 1):
        print(f"  {rank}. {method:<25} {total:>8.4f} ms total  ({wins[method]} wins)")

    overall_winner = ranked[0][0]
    print(f"\nOverall winner: {overall_winner}")

    print("\nNote: enumerate() is more Pythonic and avoids repeated indexing overhead.")


if __name__ == "__main__":
    main()
