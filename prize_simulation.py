"""
Prize Board Simulation
----------------------
Board: 40 spaces, 5 of each prize type
Prizes: $1000, $2500, $5000, $10000, $25000, $100000, $15001, RESET(x5)

Rules:
- Pick 5 random spaces (without replacement)
- Reveal in order, accumulating a running sum
- RESET space zeroes out the current running total
- Strategy A: Always reveal all 5
- Strategy B: Stop early if running total exceeds a threshold
"""

import random
import argparse


PRIZES = [1000, 2500, 5000, 10000, 25000, 100000, 15001, None]  # None = RESET
BOARD = PRIZES * 5  # 40 spaces total


def simulate_once(stop_threshold: int | None = None) -> int:
    selections = random.sample(BOARD, 5)
    running_total = 0
    for prize in selections:
        if prize is None:
            running_total = 0
        else:
            running_total += prize
        if stop_threshold is not None and running_total >= stop_threshold:
            break  # lock in winnings
    return running_total


def bucket(r: int) -> str:
    if r == 0:
        return "$0"
    elif r <= 5000:
        return "$1 - $5,000"
    elif r <= 25000:
        return "$5,001 - $25,000"
    elif r <= 100000:
        return "$25,001 - $100,000"
    elif r <= 250000:
        return "$100,001 - $250,000"
    else:
        return "$250,001+"


BUCKET_LABELS = [
    "$0",
    "$1 - $5,000",
    "$5,001 - $25,000",
    "$25,001 - $100,000",
    "$100,001 - $250,000",
    "$250,001+",
]


def run_simulations(n: int, stop_threshold: int | None = None) -> dict:
    results = [simulate_once(stop_threshold) for _ in range(n)]
    avg = sum(results) / n
    zeroed = sum(1 for r in results if r == 0)
    max_win = max(results)
    buckets = {label: 0 for label in BUCKET_LABELS}
    for r in results:
        buckets[bucket(r)] += 1
    return {
        "simulations": n,
        "average": avg,
        "max_win": max_win,
        "zeroed_pct": zeroed / n * 100,
        "buckets": buckets,
    }


def print_stats(label: str, stats: dict):
    n = stats["simulations"]
    print(f"\n{'='*50}")
    print(f"  {label}")
    print(f"{'='*50}")
    print(f"  Average winnings:  ${stats['average']:>12,.2f}")
    print(f"  Max win observed:  ${stats['max_win']:>12,}")
    print(f"  Ended at $0:        {stats['zeroed_pct']:>11.2f}%")
    print(f"\n  Outcome distribution:")
    for lbl, count in stats["buckets"].items():
        pct = count / n * 100
        print(f"    {lbl:<35} {pct:>6.2f}%")
    print(f"{'='*50}")


def main():
    parser = argparse.ArgumentParser(description="Prize board simulation")
    parser.add_argument(
        "-n", "--simulations",
        type=int,
        default=100_000,
        help="Number of simulations to run (default: 100,000)",
    )
    parser.add_argument(
        "-t", "--threshold",
        type=int,
        default=76200,
        help="Early-stop threshold in dollars (default: 76,200)",
    )
    args = parser.parse_args()

    print(f"\nRunning {args.simulations:,} simulations per strategy...")

    stats_all5 = run_simulations(args.simulations, stop_threshold=None)
    stats_stop = run_simulations(args.simulations, stop_threshold=args.threshold)

    print_stats("STRATEGY A: Reveal all 5", stats_all5)
    print_stats(f"STRATEGY B: Stop early at >= ${args.threshold:,}", stats_stop)

    diff = stats_stop["average"] - stats_all5["average"]
    sign = "+" if diff >= 0 else ""
    print(f"\n  Strategy B vs A:  {sign}${diff:,.2f} average difference")
    print()


if __name__ == "__main__":
    main()
