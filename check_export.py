"""Recompute crane queues and compare policies in a HARBOUR 2050 Closure lab CSV.

Usage: python3 check_export.py harbour-2050-shifts.csv
Python 3.9+, standard library only. Reads a local file and writes a summary to stdout.
Route arrivals are inputs. This does not rerun pathfinding or validate a real port.
"""

import csv
import sys
from collections import Counter
from itertools import product

ORDERS = ("123", "132", "213", "231", "312", "321")
POLICIES = [(p, 0) for p in ORDERS] + [("auto", 0), ("auto", 1)]
CELLS = {(x, y) for x in range(1, 16) for y in (1, 4, 7)}
CELLS |= {(x, y) for x in range(0, 17, 4) for y in (2, 3, 5, 6)}
FIELDS = (
    "x y deadline_s service_s cranes policy selected_order planning_delay_s "
    "arrival_01_s arrival_02_s arrival_03_s queue_01_s queue_02_s queue_03_s "
    "last_lift_s result"
).split()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def schedule(arrivals, cranes, service):
    """Queue delivered boxes by arrival, then by box ID, on the first free crane."""
    available = [0] * cranes
    waits = [None] * len(arrivals)
    delivered = ((a, i) for i, a in enumerate(arrivals) if a is not None)
    for arrival, box in sorted(delivered):
        crane = available.index(min(available))
        start = max(arrival, available[crane])
        waits[box] = start - arrival
        available[crane] = start + service
    last = None if None in arrivals else max(available)
    return waits, last


def status(last, deadline):
    if last is None:
        return "Incomplete"
    return "On time" if last <= deadline else "Late"


def read_runs(stream):
    reader = csv.DictReader(stream, strict=True)
    require(reader.fieldnames == FIELDS, "Use the original Closure lab 'Export runs' CSV.")
    settings = set()
    runs = {}
    for line, row in enumerate(reader, 2):
        require(None not in row and None not in row.values(), f"Row {line} has missing or extra columns.")
        cell = int(row["x"]), int(row["y"])
        cranes, delay = int(row["cranes"]), int(row["planning_delay_s"])
        policy = row["policy"]
        key = (cell, cranes, policy, delay)
        deadline, service = int(row["deadline_s"]), int(row["service_s"])
        settings.add((deadline, service))
        require(deadline in (26, 28) and service in (2, 3, 4), f"Unknown settings at row {line}.")
        require(cell in CELLS and cranes in (1, 2) and (policy, delay) in POLICIES,
                f"Unexpected case at row {line}: {key}")
        require(key not in runs, f"Duplicate case at row {line}: {key}")
        chosen = row["selected_order"]
        require(chosen in ORDERS and (policy == "auto" or chosen == policy),
                f"Unexpected order at row {line}.")
        arrivals = [int(v) if v else None for v in (row[f"arrival_0{i}_s"] for i in range(1, 4))]
        require(all(delay <= t <= delay + 40 for t in arrivals if t is not None),
                f"Arrival outside the 40 s route horizon at row {line}.")
        waits, last = schedule(arrivals, cranes, service)
        for i, wait in enumerate(waits, 1):
            require(row[f"queue_0{i}_s"] == ("" if wait is None else str(wait)),
                    f"Queue mismatch at row {line}, box {i}.")
        require(row["last_lift_s"] == ("" if last is None else str(last)),
                f"Last lift mismatch at row {line}.")
        require(row["result"] == status(last, deadline), f"Outcome mismatch at row {line}.")
        runs[key] = (last, chosen, arrivals)

    require(len(settings) == 1, "Expected a single cut-off and lift duration.")
    expected = len(CELLS) * 2 * len(POLICIES)
    require(len(runs) == expected, f"Expected {expected} distinct cases, found {len(runs)}.")
    return runs, settings.pop()


def check_selector(runs):
    """Compare each automatic choice with all six fixed orders for that closure."""
    for cell, cranes in product(CELLS, (1, 2)):
        fixed = [runs[cell, cranes, order, 0] for order in ORDERS]
        complete = [case for case in fixed if case[0] is not None]
        require(complete, f"No complete order at {cell} with {cranes} crane(s).")
        # The lowest order code breaks ties on last lift time.
        finish, chosen, arrivals = min(complete)
        for delay in (0, 1):
            expected = finish + delay, chosen, [t + delay for t in arrivals]
            require(runs[cell, cranes, "auto", delay] == expected,
                    f"Selector mismatch at {cell}, {cranes} crane(s), {delay} s delay.")


def report(runs, deadline, service):
    print(f"Checked {len(runs):,} runs • {len(CELLS)} closures • cut-off {deadline} s • lift {service} s")
    print("Cranes  Policy  Delay(s)  On time  Late  Incomplete")
    for cranes in (1, 2):
        passed = {}
        for policy, delay in POLICIES:
            outcomes = {cell: status(runs[cell, cranes, policy, delay][0], deadline) for cell in CELLS}
            counts = Counter(outcomes.values())
            passed[policy, delay] = {cell for cell, outcome in outcomes.items() if outcome == "On time"}
            print(f"{cranes:6}  {policy:>6}  {delay:8}  {counts['On time']:7}  "
                  f"{counts['Late']:4}  {counts['Incomplete']:10}")
        original, revised = passed["123", 0], passed["231", 0]
        print(f"123 to 231 with {cranes} crane(s): "
              f"{len(revised - original)} gains, {len(original - revised)} losses.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check_export.py harbour-2050-shifts.csv")
    try:
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as source:
            runs, (deadline, service) = read_runs(source)
        check_selector(runs)
        report(runs, deadline, service)
    except (OSError, ValueError, csv.Error) as error:
        sys.exit(f"Check failed: {error}")
