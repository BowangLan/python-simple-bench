import random
import timeit

# Sorted vs Unsorted - branch prediction effects
def sum_above_threshold(xs, threshold):
    total = 0
    for x in xs:
        if x > threshold:
            total += x
    return total


def main():
    random.seed(42)
    sizes = [10_000, 100_000, 1_000_000, 10_000_000]

    methods = ["sorted", "unsorted"]
    total_times = {m: 0.0 for m in methods}
    wins = {m: 0 for m in methods}

    for size in sizes:
        data_unsorted = [random.randint(0, 255) for _ in range(size)]
        data_sorted = sorted(data_unsorted)
        threshold = 128  # ~50% of values pass

        # Verify both produce same result
        assert sum_above_threshold(data_sorted, threshold) == sum_above_threshold(data_unsorted, threshold)

        number = 100 if size <= 100_000 else (10 if size <= 1_000_000 else 1)
        repeat = 5

        times_sorted = timeit.repeat(lambda: sum_above_threshold(data_sorted, threshold), number=number, repeat=repeat)
        times_unsorted = timeit.repeat(lambda: sum_above_threshold(data_unsorted, threshold), number=number, repeat=repeat)

        best_sorted = min(times_sorted) / number * 1000
        best_unsorted = min(times_unsorted) / number * 1000

        results = {
            "sorted": best_sorted,
            "unsorted": best_unsorted,
        }

        for m, t in results.items():
            total_times[m] += t

        winner = min(results, key=results.get)
        wins[winner] += 1

        speedup = best_unsorted / best_sorted if best_sorted > 0 else 0

        print(f"Size: {size:>10,}")
        print(f"  sorted data     {best_sorted:>10.4f} ms")
        print(f"  unsorted data   {best_unsorted:>10.4f} ms")
        print(f"  speedup:        {speedup:>10.2f}x")
        print()

    # Conclusion & Ranking
    print("=" * 50)
    print("CONCLUSION & RANKING")
    print("=" * 50)

    ranked = sorted(total_times.items(), key=lambda x: x[1])
    print("\nBy total time (lower is better):")
    for rank, (method, total) in enumerate(ranked, 1):
        print(f"  {rank}. {method:<20} {total:>10.4f} ms total  ({wins[method]} wins)")

    overall_winner = ranked[0][0]
    print(f"\nOverall winner: {overall_winner}")

    print("\nNote: Sorted data has predictable branches (all False, then all True).")
    print("      Unsorted data causes ~50% branch mispredictions.")


if __name__ == "__main__":
    main()
