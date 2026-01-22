import random
import timeit

# Branchless vs Branchy code
def sum_positive_branchy(xs):
    total = 0
    for x in xs:
        if x > 0:
            total += x
    return total

def sum_positive_branchless_mult(xs):
    total = 0
    for x in xs:
        total += x * (x > 0)
    return total

def sum_positive_branchless_max(xs):
    total = 0
    for x in xs:
        total += max(x, 0)
    return total

def sum_positive_branchless_abs(xs):
    # (x + abs(x)) // 2 equals x if x > 0, else 0
    total = 0
    for x in xs:
        total += (x + abs(x)) // 2
    return total


def main():
    random.seed(42)
    sizes = [10_000, 100_000, 1_000_000, 10_000_000]

    methods = ["if x > 0", "x * (x > 0)", "max(x, 0)", "(x + abs(x)) // 2"]
    total_times = {m: 0.0 for m in methods}
    wins = {m: 0 for m in methods}

    for size in sizes:
        # ~50% positive, ~50% negative (worst case for branch prediction)
        data = [random.randint(-1000, 1000) for _ in range(size)]

        # Verify all produce same result
        expected = sum_positive_branchy(data)
        assert sum_positive_branchless_mult(data) == expected
        assert sum_positive_branchless_max(data) == expected
        assert sum_positive_branchless_abs(data) == expected

        number = 100 if size <= 100_000 else (10 if size <= 1_000_000 else 1)
        repeat = 5

        times_branchy = timeit.repeat(lambda: sum_positive_branchy(data), number=number, repeat=repeat)
        times_mult = timeit.repeat(lambda: sum_positive_branchless_mult(data), number=number, repeat=repeat)
        times_max = timeit.repeat(lambda: sum_positive_branchless_max(data), number=number, repeat=repeat)
        times_abs = timeit.repeat(lambda: sum_positive_branchless_abs(data), number=number, repeat=repeat)

        best_branchy = min(times_branchy) / number * 1000
        best_mult = min(times_mult) / number * 1000
        best_max = min(times_max) / number * 1000
        best_abs = min(times_abs) / number * 1000

        results = {
            "if x > 0": best_branchy,
            "x * (x > 0)": best_mult,
            "max(x, 0)": best_max,
            "(x + abs(x)) // 2": best_abs,
        }

        for m, t in results.items():
            total_times[m] += t

        winner = min(results, key=results.get)
        wins[winner] += 1

        print(f"Size: {size:>10,}")
        print(f"  if x > 0 (branchy)      {best_branchy:>10.4f} ms")
        print(f"  x * (x > 0)             {best_mult:>10.4f} ms")
        print(f"  max(x, 0)               {best_max:>10.4f} ms")
        print(f"  (x + abs(x)) // 2       {best_abs:>10.4f} ms")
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

    print("\nNote: In Python, branchless techniques may not always win due to")
    print("      interpreter overhead. In C/C++, branchless often wins clearly.")


if __name__ == "__main__":
    main()
