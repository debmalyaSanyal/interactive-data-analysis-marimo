# Author email: 22f3003000@ds.study.iitm.ac.in
# This Marimo notebook demonstrates interactive data analysis with
# clear data flow between cells.

import marimo

__generated_with__ = "0.8.0"
app = marimo.App()

# ─────────────────────────────────────────────
# Cell 1: Core imports and config
# Data flow:
#   - Provides numpy, pandas, matplotlib, and mo to later cells.
# ─────────────────────────────────────────────
@app.cell
def __():
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import marimo as mo

    # Make plots a bit cleaner
    plt.style.use("default")

    return np, pd, plt, mo

# ─────────────────────────────────────────────
# Cell 2: Interactive slider widget
# Data flow:
#   - Exposes `sample_size_slider` to downstream cells.
#   - Other cells can read `sample_size_slider.value`.
# ─────────────────────────────────────────────
@app.cell
def __(mo):
    sample_size_slider = mo.ui.slider(
        start=10,
        stop=500,
        step=10,
        label="Sample size (number of observations)",
        value=100,
    )
    sample_size_slider  # display the widget
    return sample_size_slider

# ─────────────────────────────────────────────
# Cell 3: Generate synthetic data based on the slider
# Variable dependency:
#   - Depends on `sample_size_slider` (from Cell 2) and `np`, `pd` (from Cell 1).
# Data flow:
#   - Produces `df`, `sample_size`, `mean_value`, `std_value` for later cells.
# ─────────────────────────────────────────────
@app.cell
def __(np, pd, sample_size_slider):
    sample_size = sample_size_slider.value

    # Simulate some relationship: y = 3x + noise
    x = np.linspace(0, 10, sample_size)
    noise = np.random.normal(loc=0, scale=2.0, size=sample_size)
    y = 3 * x + noise

    df = pd.DataFrame({"x": x, "y": y})

    mean_value = df["y"].mean()
    std_value = df["y"].std()

    df  # show the head of the dataframe in the UI
    return df, sample_size, mean_value, std_value

# ─────────────────────────────────────────────
# Cell 4: Plot the relationship between x and y
# Variable dependency:
#   - Depends on `df` from Cell 3 and `plt` from Cell 1.
# Data flow:
#   - Uses the generated data to create a visualization.
# ─────────────────────────────────────────────
@app.cell
def __(df, plt):
    fig, ax = plt.subplots()
    ax.scatter(df["x"], df["y"], alpha=0.6)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Simulated linear relationship: y = 3x + noise")

    fig  # display the plot
    return fig

# ─────────────────────────────────────────────
# Cell 5: Dynamic markdown based on widget state
# Variable dependency:
#   - Depends on `sample_size`, `mean_value`, `std_value` from Cell 3
#     and `mo` from Cell 1.
# Data flow:
#   - Creates a markdown summary that updates whenever the slider changes.
# ─────────────────────────────────────────────
@app.cell
def __(mo, sample_size, mean_value, std_value):
    markdown_summary = mo.md(
        f"""
### Dataset summary

- **Current sample size**: `{sample_size}`
- **Mean of y**: `{mean_value:.2f}`
- **Standard deviation of y**: `{std_value:.2f}`

As you move the slider, the dataset is regenerated and these statistics are
updated automatically, demonstrating **variable dependencies across cells**.
"""
    )

    markdown_summary
    return markdown_summary

# ─────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────
if __name__ == "__main__":
    app.run()
