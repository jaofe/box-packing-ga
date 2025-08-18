import random
import matplotlib.pyplot as plt
from greed_packing import Box, Container
from show_container import show
import csv

#GA PARAMS
POP_SIZE = 20
GENERATIONS = 10
MUT_RATE = 0.2
TOURNAMENT_SIZE = 3

# CONTAINER SIZE
LENGTH = 600
WIDTH = 244
HEIGHT = 260

# BOX DATA
BOXES = "box_data_old.csv"


def load_boxes_from_csv(filename):
    boxes_data = []
    with open(filename, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            qty = int(row["qty"])
            w = int(row["width"])
            l = int(row["length"])
            h = int(row["height"])
            boxes_data.append((qty, w, l, h))
    return boxes_data


def load_viable_boxes(filename):
    all_boxes = load_boxes_from_csv(filename)
    viable_boxes = []

    for qty, w, l, h in all_boxes:
        container = Container(LENGTH, WIDTH, HEIGHT)
        boxes_of_type = [Box(w, l, h) for _ in range(qty)]

        container.fill_container(boxes_of_type)

        fitted = len(container.placed_boxes)
        viable_boxes.extend([Box(w, l, h) for _ in range(fitted)])

    return viable_boxes

boxes = load_viable_boxes(BOXES)

# GA METHODS

def fitness(chromosome):
    container = Container(length=LENGTH, width=WIDTH, height=HEIGHT)
    ordered_boxes = [boxes[i] for i in chromosome]
    container.fill_container(ordered_boxes)
    total_volume = sum(b.length * b.width * b.height for b in container.placed_boxes)
    container_volume = container.length * container.width * container.height
    return total_volume / container_volume, container

# Permutation Representation
def create_chromosome():
    chromosome = list(range(len(boxes)))
    random.shuffle(chromosome)
    return chromosome

# Inversion Mutation
def mutate(chromosome): 
    start, end = sorted(random.sample(range(len(chromosome)), 2)) 
    chromosome[start:end] = reversed(chromosome[start:end]) 
    return chromosome

# Order Crossover
def crossover(parent1, parent2):
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))

    child = [None] * size

    child[start:end] = parent1[start:end]

    p2_genes = [gene for gene in parent2 if gene not in child]
    p2_index = 0

    for i in range(size):
        if child[i] is None:
            child[i] = p2_genes[p2_index]
            p2_index += 1

    return child

# Tournament parent selection
def tournament_selection(population):
    competitors = random.sample(population, TOURNAMENT_SIZE)
    return max(competitors, key=lambda ind: ind[0])

# Main Loop

population = []
for _ in range(POP_SIZE):
    chromo = create_chromosome()
    fit, cont = fitness(chromo)
    population.append((fit, chromo, cont))

fitness_history = []

for gen in range(GENERATIONS):
    new_population = []
    for i in range(POP_SIZE):
        parent1 = tournament_selection(population)
        parent2 = tournament_selection(population)

        child_chromo = crossover(parent1[1], parent2[1])

        if random.random() < MUT_RATE:
            child_chromo = mutate(child_chromo)

        fit, cont = fitness(child_chromo)
        new_population.append((fit, child_chromo, cont))

    combined = population + new_population

    #fitness based selection
    population = sorted(combined, key=lambda ind: ind[0], reverse=True)[:POP_SIZE]
    
    best_fitness = max(population, key=lambda ind: ind[0])[0]
    fitness_history.append(best_fitness)

    print(f"Generation {gen+1}: Best fitness = {best_fitness:.4f}")

# Show final result
best_fit, best_chromo, best_container = max(population, key=lambda ind: ind[0])
print(f"\nBest fitness: {best_fit:.4f}")
print(best_container)
show(best_container)

plt.figure(figsize=(8, 5))
plt.plot(range(1, GENERATIONS+1), fitness_history, marker='o')
plt.title("Best Fitness per Generation")
plt.xlabel("Generation")
plt.ylabel("Best Fitness")
plt.grid(True)
plt.show()