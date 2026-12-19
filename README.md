# ENSO and the Southwest Monsoon in Maharashtra

How strongly do El Nino and La Nina affect monsoon rainfall and crop yields across Maharashtra, and how much of that can be forecast in advance?

The project is a sequence of Jupyter notebooks, from data preparation to modelling and evaluation, with experiments tracked in MLflow.

## Headline results

Details are in [reports/final_report.md](reports/final_report.md).

- In El Nino years, Vidarbha and Madhya Maharashtra had a deficient monsoon 40% of the time (6 of 15 years). Samples are small and confidence intervals wide.
- Marathwada rainfall correlates at r = -0.45 with *concurrent* (Jul-Sep) ENSO, but at r = +0.06 with the ENSO state known on 31 May.
- Pre-season rainfall skill over climatology is small.
- For 2026, Marathwada's rainfall was about 42% below the training mean. No pre-season model predicted a deficit of that size.
- District yield skill is weak and uncertain on the available record.

## Notebooks

| # | Notebook | Stage |
|---|---|---|
| 00 | [Setup and utilities](notebooks/00_setup_and_utils.ipynb) | Shared config, helpers, MLflow |
| 01 | [Data acquisition](notebooks/01_data_acquisition.ipynb) | Download inputs |
| 02 | [Data cleaning](notebooks/02_data_cleaning.ipynb) | Parse, grid to subdivision, quality checks |
| 03 | [Exploratory analysis](notebooks/03_exploratory_analysis.ipynb) | ENSO-rainfall relationships |
| 04 | [Feature engineering](notebooks/04_feature_engineering.ipynb) | Features known by 31 May, leakage test |
| 05 | [Statistical models](notebooks/05_baseline_statistical_models.ipynb) | Climatology, OLS, ridge, elastic net, logistic |
| 06 | [Machine learning](notebooks/06_machine_learning_models.ipynb) | RF, GBM, LightGBM, XGBoost, SHAP |
| 07 | [Crop yield](notebooks/07_crop_yield_models.ipynb) | District yield models at three forecast dates |
| 08 | [Evaluation](notebooks/08_model_evaluation.ipynb) | Skill, confidence intervals, permutation tests |
| 09 | [2026 case study](notebooks/09_case_study_2026.ipynb) | Held-out year against observations |
| 10 | [Final reporting](notebooks/10_final_reporting.ipynb) | Generates `reports/final_report.md` |
| 11 | [Predictability experiments](notebooks/11_predictability_experiments.ipynb) | Ocean information, forecast date, spatial scale |
| 12 | [Forecast information](notebooks/12_forecast_information.ipynb) | Does a seasonal forecast issued on 1 May recover the ocean-information gain? |
| 13 | [All-India data](notebooks/13_all_india_data.ipynb) | Seasonal rainfall for the 34 mainland meteorological subdivisions |
| 14 | [All-India predictability](notebooks/14_all_india_predictability.ipynb) | Is the ocean-information gain specific to Maharashtra? |
| 15 | [All-India forecasts](notebooks/15_all_india_forecasts.ipynb) | Do real seasonal forecasts add skill across India? |
| 16 | [Simulation study](notebooks/16_simulation_study.ipynb) | Chance rates, power and winner's curse for subdivision-level skill claims |
| 17 | [Multi-system forecasts](notebooks/17_multi_system_forecasts.ipynb) | Do several forecast systems give the same answer? |
| 18 | [Training-length check](notebooks/18_training_length_check.ipynb) | Does a short training record explain the missing gain? |
| 19 | [Exploratory designs](notebooks/19_exploratory_designs.ipynb) | Two ways of letting forecasts use the long observed record |
| 20 | [Dry spells and onset](notebooks/20_dry_spells_and_onset.ipynb) | Are within-season risks more foreseeable than the seasonal total? |
| 21 | [Ridge sensitivity](notebooks/21_ridge_sensitivity.ipynb) | Do the results depend on the penalty or the climatology? |
| 22 | [Correlation by scale](notebooks/22_correlation_by_scale.ipynb) | Forecast correlation for subdivisions, regions and all India |
| 23 | [Chance by penalty](notebooks/23_chance_by_penalty.ipynb) | Chance-hotspot comparison at other penalties |
| 24 | [Nested penalty](notebooks/24_nested_penalty.ipynb) | Penalty chosen from earlier years only |
| 25 | [Persistence of gains](notebooks/25_persistence_of_gains.ipynb) | Do the leading subdivisions stay ahead? |

## Structure

```text
├── notebooks/          all project code, 00-25
├── config/             regions, features, model settings
├── data/               inputs and intermediate files (not committed)
├── models/             model selection record
├── reports/            final report, figures, result tables
├── docs/               methodology
├── tests/              structural checks (pytest)
├── run_all.ps1         run every notebook in order
└── requirements.txt
```

## Setup

Python 3.10. The notebooks use a Jupyter kernel named `venv310`.

```powershell
python -m venv C:\venv310
C:\venv310\Scripts\python.exe -m pip install -r requirements.txt
C:\venv310\Scripts\python.exe -m ipykernel install --user --name venv310
```

Data is not included. Copy `config/sources.example.yaml` to `_private/sources.yaml` and fill in the download endpoints, or place already downloaded files in `data/`. Notebooks 07 and 11 also use a district crop statistics file at `data/raw/crops/district_yields.xls`.

## Running

Open the notebooks in VS Code and run them in numerical order, or:

```powershell
.\run_all.ps1
```

## Experiment tracking

```powershell
C:\venv310\Scripts\mlflow.exe ui --backend-store-uri sqlite:///mlflow.db --workers 1
```

Then open http://127.0.0.1:5000.

## License

Code is released under the [MIT License](LICENSE).
