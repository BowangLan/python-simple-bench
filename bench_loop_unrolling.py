import random
import timeit

# Loop unrolling - fewer branch instructions
def sum_normal(xs):
    total = 0
    for x in xs:
        total += x
    return total

def sum_unrolled_2(xs):
    total = 0
    n = len(xs)
    i = 0
    while i + 1 < n:
        total += xs[i] + xs[i + 1]
        i += 2
    while i < n:
        total += xs[i]
        i += 1
    return total

def sum_unrolled_4(xs):
    total = 0
    n = len(xs)
    i = 0
    while i + 3 < n:
        total += xs[i] + xs[i + 1] + xs[i + 2] + xs[i + 3]
        i += 4
    while i < n:
        total += xs[i]
        i += 1
    return total

def sum_unrolled_8(xs):
    total = 0
    n = len(xs)
    i = 0
    while i + 7 < n:
        total += xs[i] + xs[i + 1] + xs[i + 2] + xs[i + 3] + xs[i + 4] + xs[i + 5] + xs[i + 6] + xs[i + 7]
        i += 8
    while i < n:
        total += xs[i]
        i += 1
    return total

def sum_builtin(xs):
    return sum(xs)


def main():
    random.seed(42)
    sizes = [10_000, 100_000, 1_000_000, 10_000_000]

    methods = ["normal loop", "unrolled x2", "unrolled x4", "unrolled x8", "sum()"]
    total_times = {m: 0.0 for m in methods}
    wins = {m: 0 for m in methods}

    for size in sizes:
        data = [random.randint(1, 100) for _ in range(size)]

        # Verify all produce same result
        expected = sum_normal(data)
        assert sum_unrolled_2(data) == expected
        assert sum_unrolled_4(data) == expected
        assert sum_unrolled_8(data) == expected
        assert sum_builtin(data) == expected

        number = 100 if size <= 100_000 else (10 if size <= 1_000_000 else 1)
        repeat = 5

        times_normal = timeit.repeat(lambda: sum_normal(data), number=number, repeat=repeat)
        times_u2 = timeit.repeat(lambda: sum_unrolled_2(data), number=number, repeat=repeat)
        times_u4 = timeit.repeat(lambda: sum_unrolled_4(data), number=number, repeat=repeat)
        times_u8 = timeit.repeat(lambda: sum_unrolled_8(data), number=number, repeat=repeat)
        times_builtin = timeit.repeat(lambda: sum_builtin(data), number=number, repeat=repeat)

        best_normal = min(times_normal) / number * 1000
        best_u2 = min(times_u2) / number * 1000
        best_u4 = min(times_u4) / number * 1000
        best_u8 = min(times_u8) / number * 1000
        best_builtin = min(times_builtin) / number * 1000

        results = {
            "normal loop": best_normal,
            "unrolled x2": best_u2,
            "unrolled x4": best_u4,
            "unrolled x8": best_u8,
            "sum()": best_builtin,
        }

        for m, t in results.items():
            total_times[m] += t

        winner = min(results, key=results.get)
        wins[winner] += 1

        print(f"Size: {size:>10,}")
        print(f"  normal loop     {best_normal:>10.4f} ms")
        print(f"  unrolled x2     {best_u2:>10.4f} ms")
        print(f"  unrolled x4     {best_u4:>10.4f} ms")
        print(f"  unrolled x8     {best_u8:>10.4f} ms")
        print(f"  sum() builtin   {best_builtin:>10.4f} ms")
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

    print("\nNote: Loop unrolling reduces loop overhead (fewer branches).")
    print("      In Python, builtin sum() is implemented in C and wins easily.")
    print("      In C/C++, manual unrolling can outperform naive loops.")


if __name__ == "__main__":
    main()
