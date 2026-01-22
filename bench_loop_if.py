import random
import timeit

# Filter positives - three methods
def filter_loop(xs):
    pos = []
    for x in xs:
        if x > 0:
            pos.append(x)
    return pos

def filter_comprehension(xs):
    return [x for x in xs if x > 0]

def filter_builtin(xs):
    return list(filter(lambda x: x > 0, xs))


def main():
    random.seed(42)
    sizes = [1_000, 10_000, 100_000, 1_000_000]

    methods = ["for-loop", "list-comprehension", "filter+lambda"]
    total_times = {m: 0.0 for m in methods}
    wins = {m: 0 for m in methods}

    for size in sizes:
        data = [random.randint(-1000, 1000) for _ in range(size)]

        # Verify all produce same result
        assert filter_loop(data) == filter_comprehension(data) == filter_builtin(data)

        number = 1000 if size <= 10_000 else (100 if size <= 100_000 else 10)
        repeat = 5

        times_loop = timeit.repeat(lambda: filter_loop(data), number=number, repeat=repeat)
        times_comp = timeit.repeat(lambda: filter_comprehension(data), number=number, repeat=repeat)
        times_builtin = timeit.repeat(lambda: filter_builtin(data), number=number, repeat=repeat)

        best_loop = min(times_loop) / number * 1000
        best_comp = min(times_comp) / number * 1000
        best_builtin = min(times_builtin) / number * 1000

        results = {
            "for-loop": best_loop,
            "list-comprehension": best_comp,
            "filter+lambda": best_builtin,
        }

        for m, t in results.items():
            total_times[m] += t

        winner = min(results, key=results.get)
        wins[winner] += 1

        print(f"Size: {size:>10,}")
        print(f"  if x > 0: pos.append(x)   {best_loop:>8.4f} ms")
        print(f"  [x for x in xs if x > 0]  {best_comp:>8.4f} ms")
        print(f"  filter(lambda x: x > 0)   {best_builtin:>8.4f} ms")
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
