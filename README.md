# Prize Board Simulation

A Monte Carlo simulation of a prize board game with two strategies:
- **Strategy A:** Reveal all 5 picks
- **Strategy B:** Stop early once running total crosses a threshold

## Board

40 spaces, 5 each of: `$1,000`, `$2,500`, `$5,000`, `$10,000`, `$25,000`, `$100,000`, `$15,001`, and `RESET` (zeroes the running total).

## Usage

```bash
python prize_simulation.py
python prize_simulation.py -n 1000000 -t 76200
```

### Options

| Flag | Description | Default |
|---|---|---|
| `-n`, `--simulations` | Number of simulations per strategy | 100,000 |
| `-t`, `--threshold` | Early-stop threshold (dollars) for Strategy B | 76,200 |

## Requirements

Python 3.10+ (uses `int | None` syntax). No external dependencies.

## License

MIT
