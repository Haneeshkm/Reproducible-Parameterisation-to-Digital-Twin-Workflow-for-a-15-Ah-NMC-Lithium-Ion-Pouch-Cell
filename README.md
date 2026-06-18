# Reproducible Parameterisation-to-Digital-Twin Workflow for a 15 Ah NMC Pouch Cell

Executable notebooks and processed datasets accompanying the paper:

> **A Reproducible Parameterisation-to-Digital-Twin Workflow for a 15 Ah NMC
> Lithium-Ion Pouch Cell: Equivalent-Circuit Identification, Electro-Thermal
> Modelling, and Kalman-Filter State Estimation.**
> *[Authors]*, *[Journal / preprint]*, 2026. DOI: `[add when available]`

This repository contains the seven-stage Jupyter pipeline (OCV -> DCIR ->
capacity fade -> entropy coefficient -> HPPC 1-RC ECM -> electro-thermal model
-> EKF digital twin + SoH) and the processed lookup tables each stage exports.
The intent is transparency and reuse: every reported figure and table traces
to one of these notebooks.

---

## Repository contents

All files live at the repository root (flat layout):

```
NB01_Baseline_Characterisation_OCV_Capacity.ipynb   # stage 1 - OCV / capacity
NB02_DCIR_Internal_Resistance_Analysis.ipynb        # stage 2 - DCIR R0(SoC)
NB03_Capacity_Degradation_Cycling_Analysis.ipynb    # stage 3 - capacity fade
NB04_Entropy_Coefficient.ipynb                      # stage 4 - entropy coefficient
NB05_ECM_Parameter_Identification.ipynb             # stage 5 - HPPC 1-RC ECM
NB06_Thermal_Model.ipynb                            # stage 6 - electro-thermal
NB07_Digital_Twin.ipynb                             # stage 7 - EKF twin + SoH

OCV_SoC_LUT_ECM.csv                  R0_SoC_LUT_ECM.csv
NB03_Capacity_Fade_Rates.csv         NB04_Entropy_LUT.csv
NB04_Entropy_Coefficient_All.csv     R1_C1_tau_LUT.csv
NB05_ECM_Independent_Extraction.csv  NB05_ECM_Neware_Reference.csv
NB05_Validation_Summary.csv          NB06_Heat_Generation_Profile.csv
NB06_Thermal_Summary.csv             NB07_EKF_State_Estimate.csv
NB07_SoH_Projection.csv              NB07_Twin_Summary.csv

DATA.md  CITATION.cff  LICENSE  requirements.txt  paths.py  .gitignore  README.md
```

The notebooks read the processed CSVs from the repository root. A `figures/`
folder is created automatically when a notebook runs. Raw data, if obtained,
goes in a `data/raw/` folder (see **Data availability**).

A per-file description of every CSV is in [`DATA.md`](DATA.md).

---

## The pipeline

Each stage consumes the documented outputs of its predecessors and exports a
lookup table for those that follow. **Run the notebooks in numerical order
(NB01 -> NB07).**

| Stage | Notebook | Key processed output(s) |
|------:|----------|-------------------------|
| 1 | `NB01_Baseline_Characterisation_OCV_Capacity` | `OCV_SoC_LUT_ECM.csv` |
| 2 | `NB02_DCIR_Internal_Resistance_Analysis` | `R0_SoC_LUT_ECM.csv` |
| 3 | `NB03_Capacity_Degradation_Cycling_Analysis` | `NB03_Capacity_Fade_Rates.csv` |
| 4 | `NB04_Entropy_Coefficient` | `NB04_Entropy_LUT.csv`, `NB04_Entropy_Coefficient_All.csv` |
| 5 | `NB05_ECM_Parameter_Identification` | `R1_C1_tau_LUT.csv`, `NB05_ECM_Independent_Extraction.csv`, `NB05_ECM_Neware_Reference.csv`, `NB05_Validation_Summary.csv` |
| 6 | `NB06_Thermal_Model` | `NB06_Heat_Generation_Profile.csv`, `NB06_Thermal_Summary.csv` |
| 7 | `NB07_Digital_Twin` | `NB07_EKF_State_Estimate.csv`, `NB07_SoH_Projection.csv`, `NB07_Twin_Summary.csv` |

---

## Data availability

The **processed datasets** (the lookup tables and summary files above) are
included in this repository. They allow every intermediate and final result to
be inspected, plotted, and built upon - and because they live in the repo,
later stages of the pipeline (which consume these CSVs) can be re-run directly.

The **raw cell-test data** (Neware `.xlsx` exports - OCV/capacity, DCIR, HPPC,
the dynamic-current profile, the cycling tests, and the entropy relaxation
files) are **not included here** and are **available from the authors on
reasonable request.** Each notebook reads at least one raw file as a primary
input, so *full re-execution of a given stage requires the corresponding raw
data*; place any raw files you obtain in a `data/raw/` folder at the repository
root and the notebooks will find them automatically.

> If you mint a Zenodo (or figshare) archive of this repository and/or the raw
> data, add the DOI(s) here and to the paper's Data-and-Code-Availability
> statement.

---

## Setup

Tested with **Python 3.13.1** on Windows 11; other 3.11+ environments should
work.

```bash
python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
```

The notebooks resolve their paths automatically (relative to the repository),
so no path editing is needed - just launch Jupyter from the repository folder:

```bash
jupyter lab
```

---

## Running

Open each notebook and run it with **Kernel -> Restart & Run All**, in numerical
order (NB01 -> NB07): later stages depend on earlier outputs. The notebooks in
this repository are shipped without saved outputs; running them regenerates the
processed CSVs and the figures (into a `figures/` folder). Stages that read raw
data require the corresponding raw files in `data/raw/` (see above).

---

## Scope and caveats (please read before reusing the results)

This is a single-cell, methods-focused study. The following limitations are
stated in the paper and apply equally to anything reused from this repository:

- **Single sample.** All results derive from one 15 Ah NMC pouch cell;
  cell-to-cell variability is not characterised.
- **Entropy coefficient is weakly resolved.** A full fixed-SoC,
  multi-temperature regression could not be obtained from the available
  relaxation data. `S(SoC)` is assembled from a two-point direct regression (at
  34.9 % and 94.8 % SoC) plus a consecutive-pair estimate at intermediate SoC,
  and is **indicative**. Reversible-heat results that depend on it should be
  read as order-of-magnitude estimates.
- **Thermal model is unvalidated.** No cell temperature was logged; the thermal
  properties (`m`, `c_p`, `A_s`, `h`) are literature/datasheet estimates, so the
  predicted temperatures are scenario predictions, not measurements.
- **Short ageing data.** The capacity-fade rates come from 5-20 cycle tests; the
  end-of-life range (~334-1198 cycles) is an order-of-magnitude extrapolation,
  not a life prediction.
- **First-order ECM.** Dynamic-validation RMSE ~ 40 mV and post-convergence SoC
  RMSE ~ 1.47 %; both are consistent with (the SoC error modestly above) the
  range reported for this model class.

---

## Citation

If you use this code or data, please cite the paper (see `CITATION.cff`).

## License

Code in this repository is released under the MIT License (`LICENSE`).
Processed data are released under CC BY 4.0 unless stated otherwise. Please
attribute the paper above.
