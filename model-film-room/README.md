# After the buzzer

Open `index.html` locally. Each season in this film room opens its scorecard: games, margin-only Brier, stacked Brier, and the final reported Brier after the calibration stage. Bars use a shared scale across the two divisions and show only the paired calibration effect relative to stacking. No browser JavaScript or third-party assets.

The 27 rows are copied from the saved *final ensemble CV* table in the original notebook. This is a descriptive display of historical validation, not a bracket or a new 2026 evaluation. Fold averages are unweighted, as in the notebook. No game-level predictions, wagering information, or outcomes were added.

Rebuild with `perl render.pl` and check with `prove -v render.t`.
