import os
import pandas as pd
import matplotlib.pyplot as plt

code_to_localite = {
    'F11018': 'Narbonne',
    'F11023': 'Durban',
    'F66014': 'Salse',
    'F66027': 'Banyuls',
    'F34065': 'Salagou',
    'F20043': 'L\'argentella',
    'F20089': 'Cap Corse',
    'ESP099': 'VdR'
}

code_to_color = {
    'F11018': 'b',
    'F11023': 'g',
    'F66014': 'r',
    'F66027': 'c',
    'F34065': 'm',
    'F20043': 'y',
    'F20089': 'k',
    'ESP099': 'orange'
}

# accumulate DataFrames by population
for comparaison in os.listdir("./stats"):
    population_dfs = {}
    comp_path = os.path.join("./stats", comparaison)
    if not os.path.isdir(comp_path):
        continue

    for population in os.listdir(comp_path):
        pop_path = os.path.join(comp_path, population)
        if not os.path.isdir(pop_path):
            continue

        dfs = []

        # read each .tsv into the population list
        for fname in os.listdir(pop_path):
            if not fname.endswith(".tsv"):
                continue

            tsv_path = os.path.join(pop_path, fname)
            df = pd.read_csv(tsv_path, sep="\t", header=None, names=["n_pos", "depth"])
            dfs.append(df)

        # concatenate DataFrames for this population
        population_dfs[population] = pd.concat(dfs, ignore_index=True).groupby('depth')['n_pos'].sum().reset_index()
        population_dfs[population] = population_dfs[population].sort_values(by='depth')
        print(f"Processed {population} in {comparaison}")

    plt.figure(figsize=(10, 6))
    # Compute mode for each population (excluding depth==0)
    pop_modes = {}
    for population, df in population_dfs.items():
        without0 = df[df['depth'] != 0]
        if not without0.empty:
            mode = without0.loc[without0['n_pos'].idxmax()]['depth']
            pop_modes[population] = mode
            plt.plot(df['depth'], df['n_pos'], label=code_to_localite[population], color=code_to_color[population])


    if not pop_modes:
        continue

    # Find populations with lowest and highest mode
    lowest_pop = min(pop_modes, key=pop_modes.get)
    highest_pop = max(pop_modes, key=pop_modes.get)

    # Plot only these two populations
    for pop, color in zip([lowest_pop, highest_pop], ['b', 'g']):
        df = population_dfs[pop]
        plt.axvline(x=pop_modes[pop], color=color, linestyle='--', label=f"{code_to_localite[pop]} mode: {pop_modes[pop]}")

    plt.ylabel("Nombre de loci")
    plt.xlabel("Profondeur")
    plt.xlim(0, 40)
    plt.grid()
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"./plots/{comparaison}_lowest_highest_mode.png", dpi=300)
    plt.close()
