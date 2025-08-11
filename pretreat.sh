#!/bin/bash
#SBATCH --mem=2G
#SBATCH --output=slurm_logs/pretreat-%j.out
#SBATCH --error=slurm_logs/pretreat-%j.err

work_dir=$(pwd)
stats_dir="$work_dir/stats"

for dir in /storage/replicated/cirad/projects/GE2POP/2024_AGRODIV/02_results/04_results_on_mapping/stats/*; do
  if [[ -d "${dir}" ]]; then
    dir_basename=$(basename "$dir")
    mkdir -p "$stats_dir/$dir_basename"
    for subdir in "$dir"/*; do
      subdir_basename=$(basename "$subdir")
      # If this subdirectory already exists, we skip it
      if [[ -d "$stats_dir/$dir_basename/$subdir_basename" ]];
      then
        echo "Skipping existing directory: $stats_dir/$dir_basename/$subdir_basename"
        continue
      fi;
      mkdir -p "$stats_dir/$dir_basename/$subdir_basename"
      if [[ -d "$subdir" ]]; then
        for file in "$subdir"/*; do
          if [[ -f "$file" ]]; then
            filename=$(basename "$file")
            if [[ "$filename" == *".tsv" ]]; then
              echo "Processing file: $file"
              sbatch -p cpu "$work_dir/get_depth.sh" "$file" "$stats_dir/$dir_basename/$subdir_basename/${filename%.tsv}_depth.tsv"
            fi;
          fi;
        done;
      fi;
    done;
  fi;
done;
