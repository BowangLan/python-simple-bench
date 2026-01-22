import random
import string
import timeit
import io

# String concatenation - three methods
def concat_join(xs):
    return ''.join(xs)

def concat_plus(xs):
    result = ''
    for x in xs:
        result += x
    return result

def concat_stringio(xs):
    buf = io.StringIO()
    for x in xs:
        buf.write(x)
    return buf.getvalue()


def main():
    random.seed(42)
    sizes = [1_000, 10_000, 100_000, 1_000_000]

    methods = ["''.join()", "+= loop", "io.StringIO"]
    total_times = {m: 0.0 for m in methods}
    wins = {m: 0 for m in methods}

    for size in sizes:
        # Generate list of random short strings (5-15 chars each)
        data = [
            ''.join(random.choices(string.ascii_letters, k=random.randint(5, 15)))
            for _ in range(size)
        ]

        # Verify all produce same result
        assert concat_join(data) == concat_plus(data) == concat_stringio(data)

        number = 1000 if size <= 10_000 else (100 if size <= 100_000 else 10)
        repeat = 5

        times_join = timeit.repeat(lambda: concat_join(data), number=number, repeat=repeat)
        times_plus = timeit.repeat(lambda: concat_plus(data), number=number, repeat=repeat)
        times_stringio = timeit.repeat(lambda: concat_stringio(data), number=number, repeat=repeat)

        best_join = min(times_join) / number * 1000
        best_plus = min(times_plus) / number * 1000
        best_stringio = min(times_stringio) / number * 1000

        results = {
            "''.join()": best_join,
            "+= loop": best_plus,
            "io.StringIO": best_stringio,
        }

        for m, t in results.items():
            total_times[m] += t

        winner = min(results, key=results.get)
        wins[winner] += 1

        print(f"Size: {size:>10,}")
        print(f"  ''.join(xs)       {best_join:>10.4f} ms")
        print(f"  result += x       {best_plus:>10.4f} ms")
        print(f"  StringIO.write()  {best_stringio:>10.4f} ms")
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

    print("\nNote: += creates new string objects each iteration (O(n^2) worst case).")


if __name__ == "__main__":
    main()
