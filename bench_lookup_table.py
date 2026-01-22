import random
import timeit

# Lookup table vs conditional chains
NAMES_LIST = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']
NAMES_TUPLE = tuple(NAMES_LIST)
NAMES_DICT = {i: name for i, name in enumerate(NAMES_LIST)}

def number_to_name_if_chain(n):
    if n == 0: return 'zero'
    elif n == 1: return 'one'
    elif n == 2: return 'two'
    elif n == 3: return 'three'
    elif n == 4: return 'four'
    elif n == 5: return 'five'
    elif n == 6: return 'six'
    elif n == 7: return 'seven'
    elif n == 8: return 'eight'
    elif n == 9: return 'nine'
    return None

def number_to_name_match(n):
    match n:
        case 0: return 'zero'
        case 1: return 'one'
        case 2: return 'two'
        case 3: return 'three'
        case 4: return 'four'
        case 5: return 'five'
        case 6: return 'six'
        case 7: return 'seven'
        case 8: return 'eight'
        case 9: return 'nine'
    return None

def number_to_name_list(n):
    return NAMES_LIST[n]

def number_to_name_tuple(n):
    return NAMES_TUPLE[n]

def number_to_name_dict(n):
    return NAMES_DICT[n]


def main():
    random.seed(42)
    sizes = [10_000, 100_000, 1_000_000, 10_000_000]

    methods = ["if/elif chain", "match/case", "list[n]", "tuple[n]", "dict[n]"]
    total_times = {m: 0.0 for m in methods}
    wins = {m: 0 for m in methods}

    for size in sizes:
        # Random digits 0-9
        data = [random.randint(0, 9) for _ in range(size)]

        # Verify all produce same results
        expected = [number_to_name_if_chain(n) for n in data[:100]]
        assert [number_to_name_match(n) for n in data[:100]] == expected
        assert [number_to_name_list(n) for n in data[:100]] == expected
        assert [number_to_name_tuple(n) for n in data[:100]] == expected
        assert [number_to_name_dict(n) for n in data[:100]] == expected

        number = 100 if size <= 100_000 else (10 if size <= 1_000_000 else 1)
        repeat = 5

        times_if = timeit.repeat(lambda: [number_to_name_if_chain(n) for n in data], number=number, repeat=repeat)
        times_match = timeit.repeat(lambda: [number_to_name_match(n) for n in data], number=number, repeat=repeat)
        times_list = timeit.repeat(lambda: [number_to_name_list(n) for n in data], number=number, repeat=repeat)
        times_tuple = timeit.repeat(lambda: [number_to_name_tuple(n) for n in data], number=number, repeat=repeat)
        times_dict = timeit.repeat(lambda: [number_to_name_dict(n) for n in data], number=number, repeat=repeat)

        best_if = min(times_if) / number * 1000
        best_match = min(times_match) / number * 1000
        best_list = min(times_list) / number * 1000
        best_tuple = min(times_tuple) / number * 1000
        best_dict = min(times_dict) / number * 1000

        results = {
            "if/elif chain": best_if,
            "match/case": best_match,
            "list[n]": best_list,
            "tuple[n]": best_tuple,
            "dict[n]": best_dict,
        }

        for m, t in results.items():
            total_times[m] += t

        winner = min(results, key=results.get)
        wins[winner] += 1

        print(f"Size: {size:>10,}")
        print(f"  if/elif chain   {best_if:>10.4f} ms")
        print(f"  match/case      {best_match:>10.4f} ms")
        print(f"  list[n]         {best_list:>10.4f} ms")
        print(f"  tuple[n]        {best_tuple:>10.4f} ms")
        print(f"  dict[n]         {best_dict:>10.4f} ms")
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

    print("\nNote: Lookup tables (list/tuple/dict) avoid branch misprediction")
    print("      by using direct memory access instead of conditional jumps.")


if __name__ == "__main__":
    main()
