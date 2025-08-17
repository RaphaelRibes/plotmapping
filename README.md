# PlotMapping Project

## Overview
This project processes genomic depth statistics from multiple populations and comparisons, generating summary plots of depth distributions. It is designed for high-throughput environments and leverages SLURM for batch processing.

## Directory Structure
- `pretreat.sh`: Prepares and submits jobs to process raw `.tsv` files into depth summary files using SLURM.
- `get_depth.sh`: Extracts depth information from input `.tsv` files and outputs summarized depth counts.
- `plotit.py`: Aggregates processed depth data and generates comparative plots for each population and comparison.
- `stats/`: Contains processed depth summary files organized by comparison and population.
- `plots/`: Output directory for generated plots (created by `plotit.py`).
- `pixi.toml`: Environment and dependency management file (pixi).

## Installation
1. Install [pixi](https://pixi.sh/latest/installation/).
2. Create the environment:
   ```sh
   pixi install
   ```

## Usage
1. **Prepare Data**
   - Run the pretreatment script to process all `.tsv` files:
     ```sh
     bash pretreat.sh
     ```
   - This will submit SLURM jobs for each file, generating depth summary files in `stats/`.

2. **Plot Results**
   - Once all jobs are complete, generate plots:
     ```sh
     pixi run python plotit.py
     ```
   - Plots will be saved in the `plots/` directory.

## Output
- Processed depth summary files: `stats/<comparison>/<population>/*_depth.tsv`
- Plots: `plots/<comparison>_lowest_highest_mode.png`

## Notes
- SLURM is required for running the batch scripts (`pretreat.sh`, `get_depth.sh`).
- Ensure the `slurm_logs/` directory exists for log output.
- Adjust file paths in scripts if your data is stored elsewhere.

