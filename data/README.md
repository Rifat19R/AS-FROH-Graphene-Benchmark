# Processed benchmark data

Files were selected and copied byte-for-byte from the preserved evidence package. Numeric columns were not edited.

| File | Content |
|---|---|
| paired_scores_308k.csv | Per-k Q2, AS-FROH and persistence RMSE, mean-aligned errors, symmetry groups and K/K′ flags |
| quadratic_direct_replay_308k.csv | Recorded independent score calculation within the original workflow |
| corrected_baselines_308k.csv, corrected_baselines.json | Predictor and control comparisons |
| predictions_anchor_only.csv, scored_308k.csv | AS-FROH prediction and scoring records |
| per_k_convergence.csv | 324-point zero-field cutoff and vacuum sensitivity results |
| per_k_robustness.csv, robustness.json | Numerical probes and constant-shift results |
| star_id_324.npy | Symmetry star IDs on the full mesh |
| inference_diagnostics.npz | Stored singular values, full extrapolated spectrum and retained basis rank |
| field_parity.json, quadratic_reconciliation.json | Retrospective selected eigenvalue shift analysis and Q2 reconciliation |
| candidate_baselines_308k.csv, baseline_forensics.json | Investigation of an earlier unreproduced control; not part of the final scientific comparison |
| eigenvalue_convergence.json, scoring_equivalence.json, efficiency.json | Recorded convergence, equivalence and timing measurements |

`ik` is a one-based k-point index. Scores are meV unless named otherwise. The legacy column names containing `floor` refer to a zero-field numerical sensitivity scale, **not** a lower bound on error or a finite-field uncertainty estimate. The 116 selected field-response pairs provide conditional evidence consistent with a leading quadratic response, not proof of parity or a quadratic law. Timing records do not establish acceleration.
