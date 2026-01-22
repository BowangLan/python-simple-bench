import random
import timeit

# Predictable vs Random branching - branch prediction effects
def count_with_branch(xs, threshold):
    count = 0
    for x in xs:
        if x < threshold:
            count += 1
    return count


def main():
    random.seed(42)
    sizes = [100_000, 1_000_000, 10_000_000]

    # Test different branch probabilities
    probabilities = [
        ("99% taken", 0.99),
        ("90% taken", 0.90),
        ("75% taken", 0.75),
        ("50% taken", 0.50),
    ]

    print("Branch Prediction: Effect of Branch Probability")
    print("=" * 60)
    print()

    for size in sizes:
        # Generate data from 0-999
        data = [random.randint(0, 999) for _ in range(size)]

        print(f"Size: {size:>10,}")
        print("-" * 40)

        results = {}
        for name, prob in probabilities:
            threshold = int(1000 * prob)  # e.g., 99% -> threshold 990

            number = 10 if size <= 1_000_000 else 1
            repeat = 5

            times = timeit.repeat(lambda t=threshold: count_with_branch(data, t), number=number, repeat=repeat)
            best = min(times) / number * 1000
            results[name] = best

            hits = count_with_branch(data, threshold)
            actual_prob = hits / size * 100

            print(f"  {name:<15} {best:>8.4f} ms  (actual: {actual_prob:>5.1f}%)")

        # Show slowdown from most predictable to least predictable
        baseline = results["99% taken"]
        worst = results["50% taken"]
        slowdown = worst / baseline if baseline > 0 else 0
        print(f"  slowdown (50% vs 99%): {slowdown:.2f}x")
        print()

    # Conclusion
    print("=" * 60)
    print("CONCLUSION")
    print("=" * 60)
    print("\nMore predictable branches (99%/1%) are faster than")
    print("unpredictable branches (50%/50%) due to fewer mispredictions.")
    print("\nNote: Python's interpreter overhead may reduce the visible effect")
    print("      compared to compiled languages like C/C++.")


if __name__ == "__main__":
    main()
