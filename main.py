print("RUNNING MAIN FILE")

import numpy
import pandas
import matplotlib
import csv

from simulation.population import create_population, start_outbreak
from simulation.movement import move_population
from simulation.infection import spread_infection

population = create_population(200)
start_outbreak(population)

# open CSV file
with open ("data/simulation_output.csv", mode="w", newline="") as file:
    writer = csv.writer(file)

    # header row
    writer.writerow(["time", "person_id", "x", "y", "infected"])

    for step in range(50):

        move_population(population)
        spread_infection(population)

        # save data for each person
        for person in population:
            writer.writerow([
                step,
                person.person_id,
                person.x,
                person.y,
                int(person.infected)
                ])

        infected_count = sum(p.infected for p in population)
        print(f"Step {step}: {infected_count} infected")