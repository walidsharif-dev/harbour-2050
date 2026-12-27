# HARBOUR 2050 · The Last Lift

**Would you pay for a second crane if both cranes had to wait for the same container?**

[Open the interactive simulation](https://walidsharif-dev.github.io/harbour-2050/) · [Compare the earlier routing experiment](https://walidsharif-dev.github.io/night-shift/dispatch.html) · [Release notes](CHANGELOG.md)

[![Two cranes beside a container ship as three tractors approach a blocked lane in the HARBOUR 2050 simulation](media/cover.png)](https://walidsharif-dev.github.io/harbour-2050/)

Three tractors carry three containers through a fictional Western Australian harbour. A lane closes before dispatch. The ship needs the last lift to finish within 28 simulated seconds. Try your own decision before reading the result.

## Try the four plans

Use the opening closure at (8, 7) and the default four-second lift. Each choice replans the same shift from the start.

| Choice | Cranes | Last lift | Meets 28 s? |
| --- | ---: | ---: | :--- |
| Original plan | 1 | 32 s | No |
| Add a crane | 2 | 32 s | No |
| Change priority | 1 | 28 s | Yes |
| Both | 2 | 26 s | Yes |

Under the original priority, the final tractor arrives at 28 s. A crane still needs four seconds. Changing priority brings that arrival forward to 22 s. With one crane, the box then waits two seconds before the lift. **Try the 26 s cut-off** to see when the second crane changes the decision.

Choose **Why?** to compare the plans, or select a lift in the timeline. Use **Plan** for the overhead view. On the page background, Space plays or pauses and the arrow keys step through time. The interactive 3D view requires WebGL 2. The overhead view also works without it.

## Test the conclusion

**Closure lab** compares 65 possible single lane closures. **Economics** lets you change the illustrative cost of a missed shift, a second crane or a rule that chooses a priority after the closure is known. Use **Export** to inspect one shift or replay it in another browser.

With one crane, four-second lifts and a 28 s cut-off, changing the fixed priority from 123 to 231 gains nine on-time outcomes and loses eight. That is one additional on-time shift overall, with a different result in 17 cases. The automatic selector tries all six orders after learning which lane is closed. How much time can it spend choosing?

## Reproduce the closure comparison

Open the [simulation](https://walidsharif-dev.github.io/harbour-2050/) and select **Closure lab**. Keep the 28 s cut-off and 4 s lift time, then choose **Export runs**. Save [check_export.py](check_export.py) beside the downloaded CSV. Run it locally with Python 3.9 or later. It uses only the standard library.

```sh
python3 check_export.py harbour-2050-shifts.csv
```

The file contains 1,040 runs. Each of 65 closures appears with one and two cranes. For each crane count, six fixed orders and two selector delays give eight cases. Compare the same closure across plans. These are 65 scenarios on a single layout, so the 1,040 rows do not represent independent observations.

| Policy at 28 s, 4 s lifts | Cranes | On time | Late | Incomplete |
| --- | ---: | ---: | ---: | ---: |
| Fixed 123 | 1 | 56 | 5 | 4 |
| Fixed 231 | 1 | 57 | 0 | 8 |
| Selector, instant | 1 | 65 | 0 | 0 |
| Selector, 1 s delay | 1 | 0 | 65 | 0 |
| Selector, 1 s delay | 2 | 65 | 0 | 0 |

**The extra on-time shift comes with a trade-off.** Moving from 123 to 231 eliminates five late finishes but doubles the number of incomplete shifts from four to eight. Treating every missed cut-off as equally costly hides this difference.

The checker takes tractor arrivals as given. It assigns each arriving box to the first free crane, breaks arrival ties by box ID, and recalculates waiting times and the final lift. It checks both automatic choices against the fastest complete fixed order, breaking ties by the lowest order code. It checks the loading calculations only. Route planning and real terminal performance remain unverified by this test.

**Change one assumption.** Keep the cut-off at 28 s, shorten each lift to 3 s and export again. With one crane and a 1 s selector delay, the on-time count rises from 0 to 65. The apparent value of the second crane depends on the service time.

## What is being measured?

| Stage | Input | Output |
| --- | --- | --- |
| Route planning | Lane closure and tractor priority | Arrival time for each container, or a missing delivery |
| Loading | Arrivals, crane count and lift duration | Final lift time, or an incomplete shift |
| Comparison | Cut-off and illustrative shift fees | On-time count and scenario cost |

[Night Shift](https://github.com/walidsharif-dev/night-shift#when-a-different-dispatch-order-helps) measures whether vehicles arrive. HARBOUR 2050 adds a loading queue and a separate deadline. Compare these two definitions before comparing the totals.

This model uses point vehicles, immediate transfer to a shared queue and independent cranes. The exercise assumes one known lane closure at a time. Equally weighting those closures does not estimate real closure frequencies. No operational, financial or safety decision should rely on these fictional timings and costs.

## Research record and replay

[Read the research notes](https://walidsharif.com/research/harbour-2050/) · [Technical paper (PDF)](https://walidsharif.com/research/harbour-2050/Intelligence-Before-Infrastructure.pdf) · [Innovation Laboratory](https://walidsharif.com/lab/)

Start with the default closure and one crane. Record the **last tractor arrival**, **start of its lift** and **finish of its lift** separately. The original sequence gives 28, 28 and 32 seconds. With the revised priority the three times are 22, 24 and 28. Six seconds gained on the road save four seconds at the ship.

The technical paper has not undergone external peer review. Independent replication remains open. The [Civilisation 2222 experience](https://huggingface.co/spaces/walidsharif-dev/civilisation-2222) introduces the timing question. Use this repository’s public build and export settings when comparing individual shifts.

## Project record

[Walid Sharif’s ORCID record](https://orcid.org/0009-0008-0214-3095) · [Kaggle profile](https://www.kaggle.com/walidsharifdev) · [Editorial Policy](https://walidsharif.com/editorial-policy/)

[Walid Sharif](https://walidsharif.com/) commissioned the simulation in Perth, Western Australia. OpenAI Codex assisted with development, analysis, testing and writing.

The browser computes results locally. This repository carries the compiled browser edition. Its JavaScript is inspectable. The development repository is private.

For the exact version you used, record the repository revision, replay settings, deadline and export date. Third-party notices appear under **About the simulation**.
