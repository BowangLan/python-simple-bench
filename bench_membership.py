import random
import timeit

# Membership testing - three methods
def membership_list(xs, targets):
    return [t for t in targets if t in xs]

def membership_set(xs_set, targets):
    return [t for t in targets if t in xs_set]

def membership_dict(xs_dict, targets):
    return [t for t in targets if t in xs_dict]


def main():
    random.seed(42)
    sizes = [1_000, 10_000, 100_000, 1_000_000]

    methods = ["list", "set", "dict"]
    total_times = {m: 0.0 for m in methods}
    wins = {m: 0 for m in methods}

    for size in sizes:
        data_list = [random.randint(-10000, 10000) for _ in range(size)]
        data_set = set(data_list)
        data_dict = dict.fromkeys(data_list)

        # Generate targets: mix of present and absent values
        targets = [random.randint(-10000, 10000) for _ in range(1000)]

        # Verify all produce same result
        assert membership_list(data_list, targets) == membership_set(data_set, targets) == membership_dict(data_dict, targets)

        number = 100 if size <= 10_000 else (10 if size <= 100_000 else 1)
        repeat = 5

        times_list = timeit.repeat(lambda: membership_list(data_list, targets), number=number, repeat=repeat)
        times_set = timeit.repeat(lambda: membership_set(data_set, targets), number=number, repeat=repeat)
        times_dict = timeit.repeat(lambda: membership_dict(data_dict, targets), number=number, repeat=repeat)

        best_list = min(times_list) / number * 1000
        best_set = min(times_set) / number * 1000
        best_dict = min(times_dict) / number * 1000

        results = {
            "list": best_list,
            "set": best_set,
            "dict": best_dict,
        }

        for m, t in results.items():
            total_times[m] += t

        winner = min(results, key=results.get)
        wins[winner] += 1

        print(f"Size: {size:>10,}")
        print(f"  x in list   {best_list:>10.4f} ms")
        print(f"  x in set    {best_set:>10.4f} ms")
        print(f"  x in dict   {best_dict:>10.4f} ms")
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


if __name__ == "__main__":
    main()
