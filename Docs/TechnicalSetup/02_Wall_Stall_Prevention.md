# Wall Running-in-Place Prevention

- Implemented in `ALS_AnimBP` UpdateGraph.
- Tracks `WallStallTimer` when `HasMovementInput == true` and `Speed < 30.0`.
- Transitions smoothly to Idle after `0.35s` threshold.
