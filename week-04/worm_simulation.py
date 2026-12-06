"""Week 4, Section 4: model propagation using numbered hosts in memory.

No network connections, file replication or executable payloads are used.
"""

import csv
from pathlib import Path
import random


HOSTS = 60
ROUNDS = 8
SEED = 42
EVENTS_FILE = Path(__file__).resolve().with_name("worm_events.csv")


def simulate(host_count=HOSTS, rounds=ROUNDS, attempts=2, limit=None, seed=SEED):
    """Newly infected hosts start making attempts in the following round."""
    if host_count < 1 or rounds < 0 or attempts < 0 or (limit is not None and limit < 0):
        raise ValueError("Use a positive host count and non-negative round/attempt limits.")
    rng = random.Random(seed)
    infected = {0}
    history = [len(infected)]
    events = []
    allowed_attempts = attempts if limit is None else min(attempts, limit)

    for round_number in range(1, rounds + 1):
        new_infections = set()
        for source in sorted(infected):
            for _ in range(allowed_attempts):
                target = rng.randrange(host_count)
                is_new = target not in infected and target not in new_infections
                if is_new:
                    new_infections.add(target)
                events.append({
                    "round": round_number,
                    "source": f"host-{source:03d}",
                    "target": f"host-{target:03d}",
                    "result": "new_infection" if is_new else "already_infected",
                })
        infected.update(new_infections)
        history.append(len(infected))
    return history, events


def main():
    print("Section 4 - Worm propagation simulation")
    print(f"Simulated hosts: {HOSTS} | Rounds: {ROUNDS} | Random seed: {SEED}")
    print("Every simulated host is susceptible; targets are chosen randomly.")
    standard, _ = simulate(attempts=2)
    doubled, doubled_events = simulate(attempts=4)
    limited, _ = simulate(attempts=4, limit=1)

    print("\nCumulative infected hosts")
    print(f"{'Round':>5} {'2 attempts':>12} {'4 attempts':>12} {'Limited to 1':>14}")
    for round_number in range(ROUNDS + 1):
        print(f"{round_number:>5} {standard[round_number]:>12} {doubled[round_number]:>12} {limited[round_number]:>14}")

    with EVENTS_FILE.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=["round", "source", "target", "result"])
        writer.writeheader()
        writer.writerows(doubled_events)
    print("\nSimulated events saved to:", EVENTS_FILE)
    print("The CSV records the 4-attempt scenario for Section 5.")
    print("Rate limiting slows spread in this model; it does not remove infected hosts.")
    print("This is a simplified model with no recovery, patching or network segmentation.")
    print("No real network traffic was generated.")


if __name__ == "__main__":
    main()
