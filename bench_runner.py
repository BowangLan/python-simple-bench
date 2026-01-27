import timeit
import importlib.util
import sys
from pathlib import Path

from rich.console import Console
from rich.table import Table

console = Console()


def run_bench(config):
    """Run a benchmark given a config dict.

    Config should have:
        - name: benchmark name
        - params_generator: callable returning list of test inputs
        - tests: list of functions to benchmark
    """
    params_list = config["params_generator"]()
    tests = config["tests"]

    methods = [fn.__name__ for fn in tests]
    total_times = {m: 0.0 for m in methods}
    wins = {m: 0 for m in methods}

    console.print(f"[bold cyan]Benchmark:[/bold cyan] {config['name']}")
    console.print()

    for params in params_list:
        times = {}
        bench_params = {}
        for fn in tests:
            # Run once to measure baseline timing
            single_time = timeit.timeit(lambda f=fn: f(params), number=1)

            # Target ~0.2s total per timing run, with reasonable bounds
            target_time = 0.2
            number = max(1, min(10000, int(target_time / single_time))) if single_time > 0 else 1000
            repeat = 5

            t = timeit.repeat(lambda f=fn: f(params), number=number, repeat=repeat)
            times[fn.__name__] = min(t) / number * 1000
            bench_params[fn.__name__] = (number, repeat)

        for m, t in times.items():
            total_times[m] += t

        winner = min(times, key=times.get)
        wins[winner] += 1

        min_time = min(times.values())

        table = Table(title=f"Size: {len(params):,}", show_header=True, header_style="bold magenta")
        table.add_column("Method", style="cyan")
        table.add_column("Time (ms)", justify="right", style="green")
        table.add_column("Relative", justify="right")
        table.add_column("Iterations", justify="right", style="dim")

        for method, time_ms in times.items():
            n, r = bench_params[method]
            relative = time_ms / min_time
            style = "bold yellow" if method == winner else ""
            table.add_row(
                method,
                f"{time_ms:.4f}",
                f"{relative:.2f}x",
                f"number={n}, repeat={r}",
                style=style,
            )

        console.print(table)
        console.print()

    # Conclusion & Ranking
    console.rule("[bold]CONCLUSION & RANKING[/bold]")

    ranked = sorted(total_times.items(), key=lambda x: x[1])

    ranking_table = Table(title="By total time (lower is better)", show_header=True, header_style="bold blue")
    ranking_table.add_column("Rank", justify="center", style="bold")
    ranking_table.add_column("Method", style="cyan")
    ranking_table.add_column("Total Time (ms)", justify="right", style="green")
    ranking_table.add_column("Wins", justify="center", style="yellow")

    for rank, (method, total) in enumerate(ranked, 1):
        if rank == 1:
            ranking_table.add_row(
                f"[bold green]{rank}[/bold green]",
                f"[bold green]{method}[/bold green]",
                f"[bold green]{total:.4f}[/bold green]",
                f"[bold green]{wins[method]}[/bold green]",
            )
        else:
            ranking_table.add_row(str(rank), method, f"{total:.4f}", str(wins[method]))

    console.print(ranking_table)

    overall_winner = ranked[0][0]
    console.print(f"\n[bold]Overall winner:[/bold] [bold green]{overall_winner}[/bold green]")


def load_bench_module(path):
    """Load a bench module from a file path and return its config."""
    path = Path(path)
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.config


def main():
    bench_configs_dir = Path("bench_configs")
    if not bench_configs_dir.exists():
        console.print("[red]Error:[/red] bench_configs directory not found")
        sys.exit(1)

    bench_files = list(bench_configs_dir.glob("*.py"))
    if not bench_files:
        console.print("[red]Error:[/red] No benchmark files found in bench_configs/")
        sys.exit(1)

    for bench_file in bench_files:
        console.print(f"[bold]Loading benchmark:[/bold] {bench_file.name}")
        config = load_bench_module(bench_file)
        run_bench(config)
        console.print("\n" + "="*80 + "\n")


if __name__ == "__main__":
    main()
