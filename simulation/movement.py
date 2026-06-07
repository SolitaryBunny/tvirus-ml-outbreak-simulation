import random

def move_person(person):
    person.x += random.randint(-1, 1)
    person.y += random.randint(-1, 1)

    # keep inside bounds
    person.x = max(0, min(50, person.x))
    person.y = max(0, min(50, person.y))

def move_population(population):
    for person in population:
        move_person(person)