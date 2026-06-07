import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

# Load simulation data
df = pd.read_csv("data/simulation_output.csv")

# Get timesteps
timesteps = sorted(df["time"].unique())

# Create dashboard layout
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Store infection counts over time
infection_counts = []

def update(frame):

    ax1.clear()
    ax2.clear()

    current_time = timesteps[frame]

    current_data = df[df["time"] == current_time]

    infected = current_data[current_data["infected"] == 1]

    infected_count = len(infected)

    if len(infection_counts) <= frame:
        infection_counts.append(infected_count)

    # -------------------------
    # LEFT PANEL: HEATMAP
    # -------------------------

    heatmap, xedges, yedges = np.histogram2d(
        infected["x"],
        infected["y"],
        bins=20,
        range=[[0, 50], [0, 50]]
    )

    ax1.imshow(
        heatmap.T,
        origin="lower",
        extent=[0, 50, 0, 50],
        aspect="auto",
        cmap="hot",
        interpolation="bilinear"
    )

    ax1.scatter(
        infected["x"],
        infected["y"],
        c="cyan",
        s=10,
        alpha=0.5
    )

    ax1.set_title(
        f"T-Virus Heatmap\n"
        f"Timestep: {current_time} | "
        f"Infected: {infected_count}"
    )

    # -------------------------
    # RIGHT PANEL: OUTBREAK CURVE
    # -------------------------

    ax2.plot(
        range(len(infection_counts)),
        infection_counts
    )

    ax2.set_title("Outbreak Growth Curve")

    ax2.set_xlabel("Timestep")

    ax2.set_ylabel("Infected Population")

    ax2.grid(True)

# Animate dashboard
animation = FuncAnimation(
    fig,
    update,
    frames=len(timesteps),
    interval=300,
    repeat=False
)

animation.save(
    "visualization/tvirus_outbreak.gif",
    writer="pillow",
    fps=5
)

plt.tight_layout()

plt.show()