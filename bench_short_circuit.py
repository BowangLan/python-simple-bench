import random
import timeit

# Short-circuit evaluation order
def check_cheap(x):
    return x > 0

def check_expensive(x):
    # Simulate more expensive check
    return sum(range(10)) > 0 and x % 2 == 0

def eval_cheap_first_and(xs):
    count = 0
    for x in xs:
        if check_cheap(x) and check_expensive(x):
            count += 1
    return count

def eval_expensive_first_and(xs):
    count = 0
    for x in xs:
        if check_expensive(x) and check_cheap(x):
            count += 1
    return count

def eval_cheap_first_or(xs):
    count = 0
    for x in xs:
        if check_cheap(x) or check_expensive(x):
            count += 1
    return count

def eval_expensive_first_or(xs):
    count = 0
    for x in xs:
        if check_expensive(x) or check_cheap(x):
            count += 1
    return count


def main():
    random.seed(42)
    sizes = [1_000, 10_000, 100_000]

    print("Short-Circuit Evaluation: Order Matters")
    print("=" * 60)
    print()

    # Part 1: AND with mostly-false cheap check (best case for short-circuit)
    print("Part 1: AND operator (cheap check is False ~50% of time)")
    print("-" * 50)

    methods_and = ["cheap && expensive", "expensive && cheap"]
    total_times_and = {m: 0.0 for m in methods_and}

    for size in sizes:
        # ~50% positive (cheap check fails for negatives)
        data = [random.randint(-100, 100) for _ in range(size)]

        number = 100 if size <= 10_000 else 10
        repeat = 5

        times_cheap_first = timeit.repeat(lambda: eval_cheap_first_and(data), number=number, repeat=repeat)
        times_exp_first = timeit.repeat(lambda: eval_expensive_first_and(data), number=number, repeat=repeat)

        best_cheap = min(times_cheap_first) / number * 1000
        best_exp = min(times_exp_first) / number * 1000

        total_times_and["cheap && expensive"] += best_cheap
        total_times_and["expensive && cheap"] += best_exp

        speedup = best_exp / best_cheap if best_cheap > 0 else 0

        print(f"  Size {size:>6,}: cheap_first={best_cheap:>8.4f}ms  exp_first={best_exp:>8.4f}ms  speedup={speedup:.2f}x")

    print()

    # Part 2: OR with mostly-true cheap check (best case for short-circuit)
    print("Part 2: OR operator (cheap check is True ~50% of time)")
    print("-" * 50)

    methods_or = ["cheap || expensive", "expensive || cheap"]
    total_times_or = {m: 0.0 for m in methods_or}

    for size in sizes:
        data = [random.randint(-100, 100) for _ in range(size)]

        number = 100 if size <= 10_000 else 10
        repeat = 5

        times_cheap_first = timeit.repeat(lambda: eval_cheap_first_or(data), number=number, repeat=repeat)
        times_exp_first = timeit.repeat(lambda: eval_expensive_first_or(data), number=number, repeat=repeat)

        best_cheap = min(times_cheap_first) / number * 1000
        best_exp = min(times_exp_first) / number * 1000

        total_times_or["cheap || expensive"] += best_cheap
        total_times_or["expensive || cheap"] += best_exp

        speedup = best_exp / best_cheap if best_cheap > 0 else 0

        print(f"  Size {size:>6,}: cheap_first={best_cheap:>8.4f}ms  exp_first={best_exp:>8.4f}ms  speedup={speedup:.2f}x")

    # Conclusion
    print()
    print("=" * 60)
    print("CONCLUSION")
    print("=" * 60)

    print("\nAND totals:")
    for method, total in sorted(total_times_and.items(), key=lambda x: x[1]):
        print(f"  {method:<25} {total:>10.4f} ms")

    print("\nOR totals:")
    for method, total in sorted(total_times_or.items(), key=lambda x: x[1]):
        print(f"  {method:<25} {total:>10.4f} ms")

    print("\nBest practice:")
    print("  - AND: Put likely-FALSE or cheap checks FIRST")
    print("  - OR:  Put likely-TRUE or cheap checks FIRST")
    print("  This maximizes short-circuit benefits.")


if __name__ == "__main__":
    main()
