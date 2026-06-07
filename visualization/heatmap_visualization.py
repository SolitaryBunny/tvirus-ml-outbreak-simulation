import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

# Load data
df = pd.read_csv("data/simulation_output.csv")

# Get timesteps
timesteps = sorted(df["time"].unique())

# Create figure
fig, ax = plt.subplots(figsize=(8, 8))
colorbar = None

def update(frame):

    ax.clear()

    current_time = timesteps[frame]

    current_data = df[df["time"] == current_time]

    infected = current_data[current_data["infected"] == 1]

    # Create 2D histogram
    heatmap, xedges, yedges = np.histogram2d(
        infected["x"],
        infected["y"],
        bins=20,
        range=[[0, 50], [0, 50]]
    )

    # Display heatmap
    global colorbar

    image = ax.imshow(
        heatmap.T,
        origin="lower",
        extent=[0, 50, 0, 50],
        aspect="auto",
        cmap="hot",
        interpolation="bilinear"
    )

    ax.scatter(
        infected["x"],
        infected["y"],
        c="cyan",
        s=10,
        alpha=0.5
    )

    if colorbar is None:
        colorbar = fig.colorbar(image, ax=ax)
        colorbar.set_label("Infection Density")

        infected_count = len(infected)

    ax.set_title(
        f"T-Virus Heatmap | "
        f"Timestep: {current_time} | "
        f"Infected: {infected_count}"
    )

# Animate
animation = FuncAnimation(
    fig,
    update,
    frames=len(timesteps),
    interval=300
)

plt.show()