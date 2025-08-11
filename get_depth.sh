#!/bin/bash
#SBATCH --mem=4G
#SBATCH --output=slurm_logs/slurm-%j.out
#SBATCH --error=slurm_logs/slurm-%j.err

cut -f 3 "$1" | sort | uniq -c | awk '{print $1 "\t" $2}' > "$2"