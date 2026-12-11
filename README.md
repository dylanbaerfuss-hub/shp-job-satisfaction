# Job Satisfaction in Switzerland (2004–2024)

- **Module:** Data Science Methods for Management
- **Institution:** HEC Lausanne, University of Lausanne
- **Dataset:** Swiss Household Panel (SHP)
- **Study period:** 2004–2024
- **Group name:** AC

## 1. Project Overview

This project investigates differences and changes in job satisfaction
in Switzerland using 21 annual waves of the Swiss Household Panel.

The analysis focuses on three complementary perspectives:

- Occupational, demographic and employment-related differences.
- Developments in job satisfaction over time and around economic events.
- Within-person changes in job satisfaction and employment characteristics.

The project incorporates financial circumstances, education, working
conditions, employment security and longitudinal information to support
a more comprehensive investigation of job satisfaction.

Statistical relationships are interpreted as associations rather
than evidence of causality.

## 2. Data Sources

The project uses the following Swiss Household Panel resources:

- Annual individual datasets.
- Annual household datasets.
- Supplementary longitudinal personal income data.
- Supplementary longitudinal household income data.
- Official SHP documentation and survey weights.

The original SHP datasets must be obtained through authorised access.

The current preparation notebook expects the SHP files under:

    ~/Documents/swissubase_932_12_0/

The annual SAS datasets are located under:

    Data_SAS/SHP-Data-W1-W26-SAS/

The supplementary income files are located automatically within
the SHP root directory.

If the datasets are stored elsewhere, adjust the relevant file paths
in the data preparation notebook.

## 3. Project Structure

    .
    ├── 01_data_preparation.ipynb
    ├── 02_exploratory_analysis.ipynb
    ├── 03_statistical_analysis.ipynb
    ├── 04_dominance_clustering.ipynb
    ├── data/
    │   └── processed/
    │       ├── full_dataset.csv
    │       ├── employed_sample.csv
    │       ├── analysis_sample.csv
    │       └── longitudinal_sample.csv
    ├── report/
    │   ├── sections/
    │   │   ├── _introduction.qmd
    │   │   ├── _data.qmd
    │   │   ├── _eda.qmd
    │   │   ├── _analysis.qmd
    │   │   ├── _discussion.qmd
    │   │   ├── _conclusion.qmd
    │   │   └── _appendix.qmd
    │   ├── images/
    │   ├── report.qmd
    │   └── references.bib
    ├── src/
    │   ├── project_setup.py
    │   └── variable_weights.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

The processed datasets are generated locally and are not
distributed through GitHub.

## 4. Analytical Notebooks

### 01 — Data Preparation

`01_data_preparation.ipynb`

- Raw data loading and exploration.
- Variable selection, cleaning and harmonisation.
- Individual and household dataset merging.
- Supplementary income integration.
- Inflation adjustment and derived financial variables.
- Construction of longitudinal variables.
- Analytical sample selection.
- Survey weight integration.
- Dataset export and validation.

### 02 — Exploratory Data Analysis

`02_exploratory_analysis.ipynb`

- Job satisfaction distributions.
- Occupational and demographic differences.
- Employment characteristics.
- Temporal developments.
- Economic event exploration.
- Investigation of financial circumstances, working conditions and employment security.
- Weighted annual trends, changing sample composition and within-person comparisons.
- Evidence-based selection of COVID-19 for deeper investigation.

### 03 — Statistical Analysis

`03_statistical_analysis.ipynb`

- Progressive pooled OLS regressions with respondent-clustered standard errors.
- Common-sample comparisons and survey-weighted sensitivity checks.
- Consecutive-year change-score regressions and employment transition models.
- Balanced-panel COVID-19 analysis and comparative historical event models.
- Adjusted occupation-by-period interactions and Holm multiple-comparison correction.
- Model diagnostics, sensitivity analyses and supplementary original specifications.

### 04 — Relative Importance and Satisfaction Profiles

`04_dominance_clustering.ipynb`

- Dominance analysis of the full model (M4): share of the explained variance of each variable group (uses `src/variable_weights.py`).
- Weights of the job satisfaction facets in overall job satisfaction.
- Ordered logit re-estimation of M4 as a robustness check.
- k-means clustering of the satisfaction facets and description of the profiles.

The exploratory and statistical notebooks load the required
processed datasets directly and do not require the raw SHP
datasets to be processed again.

## 5. Processed Datasets

The preparation notebook generates four analytical datasets:

| Dataset | Observations | Unique respondents | Variables | Period |
|---|---:|---:|---:|---|
| Full dataset | 305,462 | 45,632 | 95 | 2004–2024 |
| Employed sample | 124,769 | 22,265 | 95 | 2004–2024 |
| Analysis sample | 124,766 | 22,263 | 95 | 2004–2024 |
| Longitudinal sample | 93,444 | 16,079 | 95 | 2005–2024 |

The unit of observation is an individual in a specific survey
year, uniquely identified by `IDPERS` and `YEAR`.

The longitudinal sample contains eligible consecutive-year
observations for within-person comparisons.

All four datasets passed structural and export validation,
with no duplicate respondent-year combinations.

## 6. Installation and Environment

### Prerequisites

- Anaconda or Miniconda.
- Python 3.12.
- Quarto.
- A Jupyter-compatible notebook editor, such as VS Code.

### Create the Python environment

From the project root:

```bash
conda create -n shp-project python=3.12
conda activate shp-project
pip install -r requirements.txt
```

If the environment already exists, activate it directly:

```bash
conda activate shp-project
```

### Install Quarto

Download Quarto from:

https://quarto.org/docs/get-started/

Verify the installation:

```bash
quarto --version
quarto check
```

TinyTeX is optional and is only required if PDF rendering
is needed:

```bash
quarto install tinytex
```

## 7. Reproducing the Analysis

1. Clone the project repository.
2. Obtain authorised access to the required SHP datasets.
3. Configure the original data paths if necessary.
4. Activate the Python environment and install dependencies.
5. Open the project root in VS Code or Jupyter.
6. Run `01_data_preparation.ipynb` from a fresh kernel.
7. Verify that all four analytical datasets are exported.
8. Run `02_exploratory_analysis.ipynb` from a fresh kernel.
9. Run `03_statistical_analysis.ipynb` from a fresh kernel.
10. Render the Quarto report.

Each notebook should execute independently.

The exploratory and statistical notebooks can be rerun
without repeating data preparation, provided that the
required processed datasets are available and up to date.

## 8. Quarto Report

The academic report is organised into separate Quarto sections
within `report/sections/`.

The main report file is `report/report.qmd`, and bibliographic
references are maintained in `report/references.bib`.

To render the report, run the following from the project root:

```bash
conda activate shp-project
quarto check jupyter
cd report
quarto render report.qmd --to html
```

The current report configuration generates `report/report.html` (relative to
the project root), with embedded resources and Python code collapsed by default.
The report re-estimates statistical models using the locally prepared datasets;
rendering may take longer than opening the notebooks. Internet access may be
needed to retrieve the APA citation style. The revised report must be rendered
and inspected before it is treated as validated.

The report contains the overview, related work, research questions, data and
preparation, exploratory analysis, statistical methodology and analysis,
findings and discussion, conclusion, references and appendices. All seven
section files and the bibliography must accompany the main source.

For the final Group AC submission, use the required names `final_AC.qmd`
and `final_AC.html` and retain the supporting source files and preparation
notebook. Confirm the permitted packaging method and final author list
with the group before submission. Do not rename the development report yet.

The report template was initially developed by
[Ilia Azizi](https://iliaazizi.com/).

Original template:

https://github.com/Unco3892/datascience-template

Quarto documentation:

https://quarto.org/

Current course template: https://github.com/Elwin-Freudiger/project-template

## 9. Data Confidentiality

The Swiss Household Panel microdata are subject to
data access and distribution restrictions.

- Original SHP datasets must not be committed to GitHub.
- Processed respondent-level datasets must remain local.
- Notebook outputs must be cleared before committing.
- Credentials and personal information must not be published.
- Original data files must not be modified.

The repository distributes analytical code and documentation
rather than restricted respondent-level data.

## 10. Development and Reproducibility

- Use Git for version control.
- Write descriptive commit messages.
- Document analytical decisions and cleaning procedures.
- Use clear Python comments and Markdown explanations.
- Validate datasets after substantial modifications.
- Set random seeds where stochastic methods are used.
- Verify notebook execution from fresh kernels.
- Maintain consistency between notebooks and the Quarto report.
- Review staged files before committing or pushing changes.
- Inspect the compiled HTML for respondent-level data, identifiers, absolute local paths and unintended raw outputs before sharing or committing it.
- Treat older PDF and Word exports as superseded; do not submit them as the final report.
- Verify that citations, figures, tables and numerical findings resolve correctly in the final render.