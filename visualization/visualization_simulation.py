import pandas as pandas
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Load simulation data
df = pandas.read_csv("data/simulation_output.csv")
risk_data_frame = pandas.read_csv("data/risk_predictions.csv")

# Get unique timesteps
timesteps = sorted(df["time"].unique())

# Create figure
fig, ax = plt.subplots(figsize=(8, 8))

def update(frame):

    
    ax.clear()

    current_time = timesteps[frame]

    current_data = df[df["time"] == current_time]
    current_risk = risk_data_frame[risk_data_frame["time"] == current_time]

    high_risk = current_risk[
    (current_risk["risk_score"] > 0.7) &
    (current_risk["infected"] == 0)
]

    healthy = current_data[current_data["infected"] == 0]

    ax.scatter(
    high_risk["x"],
    high_risk["y"],
    color="black",
    label="High Risk",
    alpha=0.9,
    s=80
)

    infected = current_data[current_data["infected"] == 1]

    # Plot healthy people
    ax.scatter(
    healthy["x"],
    healthy["y"],
    color="blue",
    label="Healthy",
    alpha=0.6
)

    # Plot infected people
    ax.scatter(
    infected["x"],
    infected["y"],
    color="red",
    label="Infected",
    alpha=0.8
)

    infected_count = len(infected)
    healthy_count = len(healthy)

    ax.set_title(
    f"Timestep: {current_time} | "
    f"Infected: {infected_count} | "
    f"Healthy: {healthy_count}"
)

    ax.legend(loc="upper left")

    ax.set_xlim(0, 50)
    ax.set_ylim(0, 50)
    ax.grid(True)

# Create animation
animation = FuncAnimation(
    fig,
    update,
    frames=len(timesteps),
    interval=300
)

plt.show()