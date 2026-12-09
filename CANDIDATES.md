# Candidate review

Scores are editorial judgments, not judge results, on a 1–5 scale in the brief's priority order: debugging guidance, specific trap, concrete move, crispness, and leverage.

1. "When the bug vanishes under the debugger, stop stepping and add timestamped logs instead — the breakpoint changes the timing, and the race only shows when nothing is watching."
   Scores: 5 / 5 / 4 / 3 / 4. Names an observation-sensitive race and offers a usable move, but logging also changes timing, the causal claim is too absolute, and the closing clause spends space on atmosphere.

2. "When strings look identical but compare unequal, print the Unicode code points of both strings before changing comparison logic."
   Scores: 5 / 5 / 5 / 4 / 4. Targets visually hidden input differences and specifies exactly what evidence to inspect; it prevents an unnecessary change to correct comparison logic, although its usefulness is confined to string mismatches.

3. "If a test passes after you replace the behavior it checks with a wrong constant, repair its assertions before trusting the green result."
   Scores: 5 / 4 / 5 / 4 / 5. A concrete mutation exposes assertions that never check the claimed behavior, but a constant can accidentally be correct for the selected inputs, and the trap is broader than candidate 2.

Candidate 2 wins on the first differentiating criterion against candidate 3 (specificity), and on concreteness against candidate 1.

## Final refinement

"When strings look identical but compare unequal, dump both as Unicode code points before changing comparison logic."

Replaced "print the Unicode code points of both strings" with "dump both as Unicode code points" to remove repetition while preserving the diagnostic move. One sentence, one terminal period, no hedging.
