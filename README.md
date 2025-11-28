# SkillCorner X PySport Analytics Cup 2025

## Overview

This repository contains open-source code created for the SkillCorner X PySport Analytics Cup 2025. The project focuses on analyzing football tracking data to extract meaningful insights and build predictive models.

## Project Structure

```
skillcorner-analytics-cup-2025/
│
├── src/                    # Source code modules
│   ├── data_loading.py     # Data loading and preprocessing utilities
│   ├── feature_engineering.py  # Feature creation and transformation
│   ├── visualization.py    # Visualization and plotting functions
│   └── modeling.py         # Machine learning models and evaluation
│
├── notebooks/              # Jupyter notebooks for analysis
│   ├── 01_data_exploration.ipynb
│   ├── 02_feature_engineering.ipynb
│   ├── 03_modeling.ipynb
│   └── 04_visualization.ipynb
│
├── reports/                # Analysis reports and figures
│   ├── draft_report.md
│   └── figures/            # Generated visualizations
│
└── data/                   # Data directory (empty - see Data section)
```

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/skillcorner-analytics-cup-2025.git
cd skillcorner-analytics-cup-2025
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. Install required packages:
```bash
pip install -r requirements.txt
```

## Data

**Important:** SkillCorner tracking data is NOT included in this repository due to licensing restrictions.

To download the open data for this project, run the following script:

```bash
python src/download_data.py
```

This will download the data from the [SkillCorner Open Data repository](https://github.com/SkillCorner/opendata) and extract it to the `data/` directory.


## How to Run

### Using Jupyter Notebooks

1. Start Jupyter Notebook:
```bash
jupyter notebook
```

2. Navigate to the `notebooks/` directory and open the notebooks in order:
   - `01_data_exploration.ipynb` - Initial data exploration
   - `02_feature_engineering.ipynb` - Feature creation
   - `03_modeling.ipynb` - Model training and evaluation
   - `04_visualization.ipynb` - Results visualization

### Using Source Modules

You can also import and use the modules from the `src/` directory in your own scripts:

```python
from src.data_loading import load_data
from src.feature_engineering import create_features
from src.modeling import train_model
from src.visualization import plot_results
```

## License

MIT License - see LICENSE file for details.
