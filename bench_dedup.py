import random
import timeit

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


def main():
    random.seed(42)
    sizes = [1_000, 10_000, 100_000, 1_000_000]

    methods = ["set()", "dict.fromkeys()", "loop+seen"]
    total_times = {m: 0.0 for m in methods}
    wins = {m: 0 for m in methods}

    for size in sizes:
        # Create data with ~50% duplicates
        data = [random.randint(0, size // 2) for _ in range(size)]

        # Verify: dict.fromkeys and loop preserve order, set does not
        # So we compare sorted results for correctness
        assert sorted(dedup_set(data)) == sorted(dedup_dict(data)) == sorted(dedup_loop(data))
        # Also verify order-preserving methods match each other
        assert dedup_dict(data) == dedup_loop(data)

        number = 1000 if size <= 10_000 else (100 if size <= 100_000 else 10)
        repeat = 5

        times_set = timeit.repeat(lambda: dedup_set(data), number=number, repeat=repeat)
        times_dict = timeit.repeat(lambda: dedup_dict(data), number=number, repeat=repeat)
        times_loop = timeit.repeat(lambda: dedup_loop(data), number=number, repeat=repeat)

        best_set = min(times_set) / number * 1000
        best_dict = min(times_dict) / number * 1000
        best_loop = min(times_loop) / number * 1000

        results = {
            "set()": best_set,
            "dict.fromkeys()": best_dict,
            "loop+seen": best_loop,
        }

        for m, t in results.items():
            total_times[m] += t

        winner = min(results, key=results.get)
        wins[winner] += 1

        print(f"Size: {size:>10,}")
        print(f"  list(set(xs))            {best_set:>8.4f} ms")
        print(f"  list(dict.fromkeys(xs))  {best_dict:>8.4f} ms")
        print(f"  loop with seen set       {best_loop:>8.4f} ms")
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

    print("\nNote: set() does not preserve order; dict.fromkeys() and loop do.")


if __name__ == "__main__":
    main()
