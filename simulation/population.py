import random

class Person:

    def __init__(self, person_id):
        self.person_id = person_id

        # position in city grid
        self.x = random.randint(0,100)
        self.y = random.randint(0,100)

        # infection status
        self.infected = False
        self.time_infected = None

def create_population(size):

    population = []

    for i in range(size):
        person = Person(i)
        population.append(person)

    return population

population = create_population(5000)

def start_outbreak(population):
    patient_zero = random.choice(population)
    patient_zero.infected =True
    patient_zero.time_infected = 0