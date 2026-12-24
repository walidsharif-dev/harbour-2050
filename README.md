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

With one crane and a 28 s cut-off, changing the fixed priority from 123 to 231 gains nine on-time outcomes and loses eight. That is one additional on-time outcome overall, with a different result in 17 cases. Trying all six orders after learning which lane is closed meets the deadline in 65 of 65 cases only under the stated timing assumptions. With one second of added dispatch delay, that count falls to zero.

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

A project by [Walid Sharif](https://walidsharif.com/) in Perth, Western Australia, developed and tested with assistance from OpenAI Codex. The browser computes results locally. This repository carries the compiled browser edition. Its JavaScript is inspectable. The development repository is private.

For the exact version you used, record the repository revision, replay settings, deadline and export date. Third-party notices appear under **About the simulation**.
