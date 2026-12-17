# ENSO and monsoon rainfall in Maharashtra: results

Generated 2026-12-16 by `notebooks/10_final_reporting.ipynb`.
Inputs: 0.25-degree daily gridded rainfall 1951-2025, Oceanic Nino Index, Dipole Mode Index.

## 1. Probability of a deficient monsoon by ENSO phase

Deficient means June-September rainfall at least 20% below the 1971-2020 mean. Phase uses the concurrent July-September ONI.
Cells show probability (deficient years / years in phase; 95% Wilson interval).

| subdivision        | El Nino                | Neutral                | La Nina               |
|:-------------------|:-----------------------|:-----------------------|:----------------------|
| Konkan             | 27% (4/15; CI 11%-52%) | 11% (5/44; CI 5%-24%)  | 0% (0/16; CI 0%-19%)  |
| Madhya Maharashtra | 40% (6/15; CI 20%-64%) | 18% (8/44; CI 10%-32%) | 12% (2/16; CI 3%-36%) |
| Marathwada         | 13% (2/15; CI 4%-38%)  | 16% (7/44; CI 8%-29%)  | 6% (1/16; CI 1%-28%)  |
| Vidarbha           | 40% (6/15; CI 20%-64%) | 9% (4/44; CI 4%-21%)   | 6% (1/16; CI 1%-28%)  |

![Deficit probability](figures/03_deficit_probability.png)

## 2. Correlation of seasonal rainfall with ENSO and the IOD

| subdivision        |   DMI JJAS (concurrent) |   ONI JAS (concurrent) |   ONI MAM (known 31 May) |
|:-------------------|------------------------:|-----------------------:|-------------------------:|
| Konkan             |                   -0.04 |                  -0.26 |                     0.2  |
| Madhya Maharashtra |                   -0.11 |                  -0.3  |                     0.03 |
| Marathwada         |                   -0.35 |                  -0.45 |                     0.06 |
| Vidarbha           |                   -0.12 |                  -0.38 |                     0.07 |

The concurrent columns describe the physical relationship. The MAM column is what a forecaster actually has on 31 May.

![Running correlation](figures/03_running_correlation.png)

## 3. Can it be forecast on 31 May?

Expanding-window walk-forward validation, test years 1991-2025.

| model             |    mae |   rmse |   correlation |   msess |   msess_ci_low |   msess_ci_high |   permutation_p |   crps |
|:------------------|-------:|-------:|--------------:|--------:|---------------:|----------------:|----------------:|-------:|
| random_forest     | 15.625 | 21.743 |         0.329 |   0.095 |         -0.029 |           0.234 |           0.001 | 11.334 |
| ridge             | 15.941 | 21.819 |         0.304 |   0.089 |          0.012 |           0.187 |           0.006 | 11.378 |
| xgboost           | 15.914 | 21.899 |         0.302 |   0.082 |         -0.02  |           0.205 |           0.005 | 11.454 |
| gradient_boosting | 16.276 | 22.036 |         0.296 |   0.071 |         -0.017 |           0.172 |           0.006 | 11.571 |
| elasticnet        | 16.362 | 22.184 |         0.25  |   0.058 |          0.008 |           0.133 |           0.019 | 11.592 |
| lightgbm          | 16.443 | 22.331 |         0.248 |   0.046 |         -0.075 |           0.166 |           0.019 | 11.753 |
| ols_enso_iod      | 16.55  | 22.399 |         0.272 |   0.04  |         -0.08  |           0.166 |           0.015 | 11.763 |
| climatology       | 17.452 | 22.86  |       nan     |   0     |          0     |           0     |         nan     | 12.153 |

`ridge` beats climatology out of sample (MSESS +0.089, 95% interval above zero, permutation p < 0.05). Because it was selected on these same years, that score is optimistic and should be confirmed on a future season.

![Skill scores](figures/08_skill_scores.png)

### Predicting a deficient season

| model             |   brier |   brier_skill_score |
|:------------------|--------:|--------------------:|
| ridge             |   0.127 |               0.039 |
| gradient_boosting |   0.127 |               0.036 |
| elasticnet        |   0.128 |               0.032 |
| xgboost           |   0.129 |               0.025 |
| ols_enso_iod      |   0.129 |               0.022 |
| random_forest     |   0.13  |               0.018 |
| climatology       |   0.132 |               0     |
| lightgbm          |   0.133 |              -0.009 |
| logistic          |   0.138 |              -0.047 |

### Sensitivity to individual El Nino events (MSESS)

| model             |   all years |   without 1997-98 |   without 2002-03 |   without 2009-10 |   without 2015-16 |   without 2023-24 |
|:------------------|------------:|------------------:|------------------:|------------------:|------------------:|------------------:|
| random_forest     |       0.095 |             0.087 |             0.103 |             0.073 |             0.077 |             0.083 |
| ridge             |       0.089 |             0.083 |             0.093 |             0.069 |             0.091 |             0.076 |
| xgboost           |       0.082 |             0.075 |             0.09  |             0.059 |             0.072 |             0.067 |
| gradient_boosting |       0.071 |             0.059 |             0.079 |             0.063 |             0.072 |             0.055 |
| elasticnet        |       0.058 |             0.054 |             0.061 |             0.043 |             0.058 |             0.049 |
| lightgbm          |       0.046 |             0.036 |             0.059 |             0.025 |             0.035 |             0.029 |
| ols_enso_iod      |       0.04  |             0.029 |             0.05  |             0.012 |             0.019 |             0.026 |

## 4. Case study: 2026

Departure (%) from the 1951-2025 mean. Models were fitted on data through 2025. Retrospective, one year, observed values from a real-time grid.

| subdivision        |   OBSERVED |   climatology |   elasticnet |   gradient_boosting |   lightgbm |   ols_enso_iod |   random_forest |   ridge |   xgboost |
|:-------------------|-----------:|--------------:|-------------:|--------------------:|-----------:|---------------:|----------------:|--------:|----------:|
| Konkan             |       -9.4 |             0 |          0.6 |                -8.2 |       -5.1 |           -2.5 |            -8   |     0.7 |      -5.5 |
| Madhya Maharashtra |      -21.7 |             0 |         -4.5 |                -8.2 |       -5.1 |           -7.2 |            -9.4 |    -5.3 |      -6.1 |
| Marathwada         |      -42.2 |             0 |         -6.6 |                 6   |        3.4 |          -20.6 |            -0.3 |    -8.5 |       6.3 |
| Vidarbha           |      -24.1 |             0 |         -7.5 |                -8.2 |       -5.1 |          -13.2 |            -9.4 |   -10.4 |      -6.1 |

![2026 predictions](figures/09_case_study_2026.png)
![2026 cumulative rainfall](figures/09_cumulative_rainfall_2026.png)

## 5. District crop yields

| crop    | task              | model      |    mae |   rmse |   correlation |   skill_vs_trend |   skill_vs_no_weather |
|:--------|:------------------|:-----------|-------:|-------:|--------------:|-----------------:|----------------------:|
| bajra   | T2_pre_season     | lightgbm   | 35.677 | 45.797 |         0.548 |            0.198 |                 0.228 |
| bajra   | T2_pre_season     | ridge      | 36.431 | 47.369 |         0.425 |            0.142 |                 0.174 |
| bajra   | T3_in_season      | lightgbm   | 37.081 | 47.564 |         0.399 |            0.134 |                 0.167 |
| bajra   | T3_in_season      | ridge      | 36.251 | 47.076 |         0.44  |            0.152 |                 0.184 |
| bajra   | T4_end_of_monsoon | lightgbm   | 36.362 | 47.166 |         0.415 |            0.149 |                 0.181 |
| bajra   | T4_end_of_monsoon | ridge      | 38.034 | 48.984 |         0.29  |            0.082 |                 0.116 |
| bajra   | baseline          | no_weather | 40.885 | 52.112 |        -0.42  |           -0.039 |                 0     |
| bajra   | baseline          | trend      | 39.953 | 51.125 |       nan     |            0     |                 0.038 |
| cotton  | T2_pre_season     | lightgbm   | 36.124 | 48.25  |         0.046 |           -0.225 |                -0.188 |
| cotton  | T2_pre_season     | ridge      | 32.364 | 42.513 |         0.335 |            0.049 |                 0.077 |
| cotton  | T3_in_season      | lightgbm   | 34.731 | 46.336 |        -0.288 |           -0.13  |                -0.096 |
| cotton  | T3_in_season      | ridge      | 34.961 | 45.5   |         0.166 |           -0.089 |                -0.057 |
| cotton  | T4_end_of_monsoon | lightgbm   | 33.14  | 44.929 |        -0.031 |           -0.062 |                -0.03  |
| cotton  | T4_end_of_monsoon | ridge      | 34.818 | 45.907 |         0.126 |           -0.109 |                -0.076 |
| cotton  | baseline          | no_weather | 33.43  | 44.26  |        -0.435 |           -0.031 |                 0     |
| cotton  | baseline          | trend      | 32.924 | 43.592 |       nan     |            0     |                 0.03  |
| jowar   | T2_pre_season     | lightgbm   | 32.494 | 41.075 |         0.172 |            0.06  |                 0.061 |
| jowar   | T2_pre_season     | ridge      | 31.319 | 40.465 |         0.225 |            0.088 |                 0.088 |
| jowar   | T3_in_season      | lightgbm   | 33.694 | 41.678 |         0.207 |            0.032 |                 0.033 |
| jowar   | T3_in_season      | ridge      | 29.569 | 39.166 |         0.294 |            0.145 |                 0.146 |
| jowar   | T4_end_of_monsoon | lightgbm   | 34.275 | 42.466 |         0.146 |           -0.005 |                -0.004 |
| jowar   | T4_end_of_monsoon | ridge      | 32.242 | 41.624 |         0.219 |            0.035 |                 0.035 |
| jowar   | baseline          | no_weather | 33.023 | 42.381 |        -0.324 |           -0.001 |                 0     |
| jowar   | baseline          | trend      | 33.363 | 42.369 |       nan     |            0     |                 0.001 |
| soybean | T2_pre_season     | lightgbm   | 45.632 | 60.696 |        -0.085 |           -0.229 |                -0.381 |
| soybean | T2_pre_season     | ridge      | 40.277 | 52.518 |         0.055 |            0.08  |                -0.034 |
| soybean | T3_in_season      | lightgbm   | 43.277 | 57.415 |        -0.025 |           -0.1   |                -0.236 |
| soybean | T3_in_season      | ridge      | 45.754 | 58.452 |        -0.003 |           -0.14  |                -0.281 |
| soybean | T4_end_of_monsoon | lightgbm   | 42.976 | 57.501 |        -0.049 |           -0.103 |                -0.24  |
| soybean | T4_end_of_monsoon | ridge      | 45.914 | 58.875 |        -0.002 |           -0.156 |                -0.3   |
| soybean | baseline          | no_weather | 38.362 | 51.643 |        -0.03  |            0.11  |                 0     |
| soybean | baseline          | trend      | 40.089 | 54.755 |       nan     |            0     |                -0.124 |
| tur     | T2_pre_season     | lightgbm   | 47.385 | 69.062 |         0.309 |            0.074 |                 0.097 |
| tur     | T2_pre_season     | ridge      | 49.74  | 72.71  |         0.164 |           -0.027 |                -0.001 |
| tur     | T3_in_season      | lightgbm   | 47.866 | 70.258 |         0.189 |            0.041 |                 0.065 |
| tur     | T3_in_season      | ridge      | 51.782 | 74.093 |         0.147 |           -0.066 |                -0.039 |
| tur     | T4_end_of_monsoon | lightgbm   | 47.074 | 69.374 |         0.268 |            0.065 |                 0.089 |
| tur     | T4_end_of_monsoon | ridge      | 51.305 | 73.642 |         0.172 |           -0.053 |                -0.027 |
| tur     | baseline          | no_weather | 49.811 | 72.673 |        -0.221 |           -0.026 |                 0     |
| tur     | baseline          | trend      | 49.45  | 71.758 |       nan     |            0     |                 0.025 |

## 6. Limitations

- About 75 seasons and roughly 15 El Nino years. All intervals are wide.
- Subdivision averages hide taluka-scale drought, especially in the Madhya Maharashtra rain shadow.
- Rain-gauge density changes over 1951-2025, which can introduce inhomogeneities.
- ONI is revised and uses moving base periods; values here are as downloaded, not as known in real time.
- Grid cells are assigned to districts using present-day simplified boundaries.
- The champion is selected on the same walk-forward years that are reported.
