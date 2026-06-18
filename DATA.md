# Data dictionary and provenance

All files in `data/processed/` are derived, by the notebooks in this
repository, from raw Neware battery-cycler exports of a single commercial
**15 Ah NMC lithium-ion pouch cell (Sample 2)** sampled at 1 Hz. The raw
exports are **available from the authors on reasonable request**; they are not
included here.

Acquisition note: data were collected on a Neware battery test system under
controlled laboratory conditions. The measured discharge capacity (~16.3 Ah at
C/30) exceeds the 15 Ah datasheet rating; the nominal 15 Ah value is used as
the rated reference in the paper.

---

## Processed files

### NB01 — baseline / OCV
- **`OCV_SoC_LUT_ECM.csv`** — open-circuit-voltage lookup table, 1001 points at
  0.1 % SoC resolution. Columns: `SoC_%`, `OCV_V` (and the OCV slope where
  present). OCV range ≈ 2.726–4.190 V. Consumed by NB05, NB06, NB07.

### NB02 — DCIR
- **`R0_SoC_LUT_ECM.csv`** — direct-current ohmic resistance vs SoC from the
  1 Hz full DCIR sweep, 67 points, R0 ≈ 1.30–2.56 mΩ. Columns: SoC (%),
  averaged R0 (mΩ). Consumed by NB05 (cross-check) and NB06 (ohmic-heat term).

### NB03 — capacity fade
- **`NB03_Capacity_Fade_Rates.csv`** — linear capacity-fade rate per cycling
  test. Columns include test label, C-rate, cycle count, total fade (%),
  fade rate (%/cycle), and linear-fit R². Six short tests (5–20 cycles,
  0.5C–1.25C). Consumed by NB07 (SoH layer).

### NB04 — entropy coefficient
- **`NB04_Entropy_Coefficient_All.csv`** — the *source* S(SoC) points behind the
  curve, with method labels. Columns: `SoC_mid_pct`, `S_mV_K`, `sigma_S_mV_K`,
  `method`, `source`. Nine points: a two-point direct regression (34.9 % and
  94.8 % SoC, Sample 1) plus a consecutive-pair estimate at seven intermediate
  SoC points (48.6–81.1 %, Sample 2). **See the caveat below.**
- **`NB04_Entropy_LUT.csv`** — the interpolated entropy lookup table used
  downstream. Consumed by NB06 (reversible-heat term), valid 34.9–94.8 % SoC.

  > **Caveat (important).** A full fixed-SoC, multi-temperature regression of
  > equilibrium voltage against temperature could *not* be resolved from the
  > available data (no SoC bin had ≥2 temperatures in the strict method). The
  > entropy coefficient here is therefore an **indicative estimate**, not a
  > fully resolved measurement. The 34.9 % point is degenerate (two identical
  > voltage readings → S = 0). Treat reversible-heat results as
  > order-of-magnitude.

### NB05 — HPPC 1-RC ECM
- **`NB05_ECM_Independent_Extraction.csv`** — 1-RC parameters extracted from the
  1 Hz HPPC pulses (the set carried forward downstream). Columns include
  `SoC_pct`, pulse current, `R0_mOhm`, `R1_pulse_mOhm`, `tau_s`,
  `R1_relax_mOhm`, `C1_F`. 19 discharge pulses, SoC 0–95 %.
- **`NB05_ECM_Neware_Reference.csv`** — the instrument's internal (sub-second)
  1-RC parameters, retained as the sub-second reference.
- **`R1_C1_tau_LUT.csv`** — interpolated R0/R1/C1/τ vs SoC lookup table used by
  NB06/NB07.
- **`NB05_Validation_Summary.csv`** — dynamic-profile reconstruction accuracy.
  Independent LUT: RMSE 40.2 mV / MAE 28.2 mV; instrument LUT: RMSE 40.6 mV /
  MAE 26.8 mV (recommended: independent).

### NB06 — electro-thermal model
- **`NB06_Heat_Generation_Profile.csv`** — time series of the heat-generation
  components (ohmic, polarisation, reversible, total) along the dynamic
  profile, with SoC and the entropy-range flag.
- **`NB06_Thermal_Summary.csv`** — scalar summary: peak total heat 0.997 W
  (components 0.143 / 0.073 / 0.875 W); cumulative 1635 J irrev, −91 J rev;
  ΔT convective +0.67/+2.17 K, adiabatic +5.45/+6.87 K; sweep 1.11–4.11 K;
  51.0 % of profile outside the measured entropy range.

### NB07 — digital twin (EKF + SoH)
- **`NB07_EKF_State_Estimate.csv`** — EKF time series: SoC estimate vs
  Coulomb-counting reference, terminal-voltage reconstruction, residuals.
  Post-convergence SoC RMSE 1.47 %, voltage RMSE 32.9 mV (init offset −12 %).
- **`NB07_SoH_Projection.csv`** — capacity-retention projection from the NB03
  fade rates; indicative 80 % end-of-life ≈ 334–1198 equivalent cycles
  (extrapolated from ≤20-cycle tests).
- **`NB07_Twin_Summary.csv`** — scalar twin summary (convergence, RMSEs, peak
  predicted ΔT, SoH band).

---

## Units and conventions

- SoC in percent; resistances in mΩ; capacitance in F; time constant τ in s.
- Current sign: charge positive, discharge negative.
- Entropy coefficient S = ∂U/∂T in mV/K (small; sign changes across SoC).
- All derived numbers in the paper trace to these files via the notebooks.
