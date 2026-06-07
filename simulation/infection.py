import math

def distance(p1, p2):
    return math.sqrt((p1.x - p2.x)**2 + (p1.y - p2.y)**2)

def spread_infection(population):
    for p1 in population:
        if not p1.infected:
            continue

        for p2 in population:
            if p2.infected:
                continue

            if distance(p1, p2) < 2:
                p2.infected = True