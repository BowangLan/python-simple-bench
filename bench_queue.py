import random
import timeit
from collections import deque

# Queue operations - two methods
def queue_list(operations):
    q = []
    result = []
    for op, val in operations:
        if op == 'push':
            q.append(val)
        else:  # pop
            if q:
                result.append(q.pop(0))
    return result

def queue_deque(operations):
    q = deque()
    result = []
    for op, val in operations:
        if op == 'push':
            q.append(val)
        else:  # pop
            if q:
                result.append(q.popleft())
    return result


def main():
    random.seed(42)
    sizes = [1_000, 5_000, 10_000, 50_000]

    methods = ["list.pop(0)", "deque.popleft()"]
    total_times = {m: 0.0 for m in methods}
    wins = {m: 0 for m in methods}

    for size in sizes:
        # Generate mixed push/pop operations (60% push, 40% pop)
        operations = []
        for i in range(size):
            if random.random() < 0.6:
                operations.append(('push', i))
            else:
                operations.append(('pop', None))

        # Verify both produce same result
        assert queue_list(operations) == queue_deque(operations)

        number = 100 if size <= 5_000 else (10 if size <= 10_000 else 1)
        repeat = 5

        times_list = timeit.repeat(lambda: queue_list(operations), number=number, repeat=repeat)
        times_deque = timeit.repeat(lambda: queue_deque(operations), number=number, repeat=repeat)

        best_list = min(times_list) / number * 1000
        best_deque = min(times_deque) / number * 1000

        results = {
            "list.pop(0)": best_list,
            "deque.popleft()": best_deque,
        }

        for m, t in results.items():
            total_times[m] += t

        winner = min(results, key=results.get)
        wins[winner] += 1

        speedup = best_list / best_deque if best_deque > 0 else 0

        print(f"Size: {size:>10,}")
        print(f"  list.pop(0)       {best_list:>10.4f} ms")
        print(f"  deque.popleft()   {best_deque:>10.4f} ms")
        print(f"  speedup:          {speedup:>10.1f}x")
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

    print("\nNote: list.pop(0) is O(n) - shifts all elements. deque.popleft() is O(1).")


if __name__ == "__main__":
    main()
