import random
import timeit
from collections import Counter, defaultdict

# Counting - three methods
def count_counter(xs):
    return Counter(xs)

def count_defaultdict(xs):
    counts = defaultdict(int)
    for x in xs:
        counts[x] += 1
    return counts

def count_manual(xs):
    counts = {}
    for x in xs:
        counts[x] = counts.get(x, 0) + 1
    return counts


def main():
    random.seed(42)
    sizes = [1_000, 10_000, 100_000, 1_000_000]

    methods = ["Counter", "defaultdict(int)", "manual dict"]
    total_times = {m: 0.0 for m in methods}
    wins = {m: 0 for m in methods}

    for size in sizes:
        # Create data with varying cardinality (~10% unique values)
        data = [random.randint(0, size // 10) for _ in range(size)]

        # Verify all produce same counts
        result_counter = dict(count_counter(data))
        result_default = dict(count_defaultdict(data))
        result_manual = count_manual(data)
        assert result_counter == result_default == result_manual

        number = 1000 if size <= 10_000 else (100 if size <= 100_000 else 10)
        repeat = 5

        times_counter = timeit.repeat(lambda: count_counter(data), number=number, repeat=repeat)
        times_default = timeit.repeat(lambda: count_defaultdict(data), number=number, repeat=repeat)
        times_manual = timeit.repeat(lambda: count_manual(data), number=number, repeat=repeat)

        best_counter = min(times_counter) / number * 1000
        best_default = min(times_default) / number * 1000
        best_manual = min(times_manual) / number * 1000

        results = {
            "Counter": best_counter,
            "defaultdict(int)": best_default,
            "manual dict": best_manual,
        }

        for m, t in results.items():
            total_times[m] += t

        winner = min(results, key=results.get)
        wins[winner] += 1

        print(f"Size: {size:>10,}")
        print(f"  Counter(xs)              {best_counter:>8.4f} ms")
        print(f"  defaultdict(int) loop    {best_default:>8.4f} ms")
        print(f"  dict.get(x, 0) + 1       {best_manual:>8.4f} ms")
        print()

    # Conclusion & Ranking
    print("=" * 50)
    print("CONCLUSION & RANKING")
    print("=" * 50)

    ranked = sorted(total_times.items(), key=lambda x: x[1])
    print("\nBy total time (lower is better):")
    for rank, (method, total) in enumerate(ranked, 1):
        print(f"  {rank}. {method:<20} {total:>8.4f} ms total  ({wins[method]} wins)")

    overall_winner = ranked[0][0]
    print(f"\nOverall winner: {overall_winner}")


if __name__ == "__main__":
    main()
