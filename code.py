# Source - https://stackoverflow.com/a/21205851
# Posted by Rushy Panchal, modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-25, License - CC BY-SA 3.0
# MODIFIED

from hashlib import new
import random
from random import choice
import tomllib
# Source - https://docs.python.org/3/library/tomllib.html
with open("toml_file.toml", "rb") as f: 
    data = tomllib.load(f)




nucleotides = ['A', 'G', 'C', 'T']
length = 50
L0 = ''
for i in range(length):
    base=choice(nucleotides)
    L0+=base
print(f"The ancestor: {L0}")

# Source - https://stackoverflow.com/a/66564019
# Posted by tobias_k
# Retrieved 2026-12-25, License - CC BY-SA 4.0
# MODIFIED and turned into a function

number_of_gens = 15
mutation_probability = 0.1
generations = [[("L0", L0)]]
split_generations = [5, 10]

def mutate(sequence, mutation_probability):
    """
    Takes a sequence and mutates it based on the given probability
    """
    return "".join("_" if random.random() < mutation_probability else c for c in sequence)

for gen in range(1, number_of_gens + 1):
    new_generation = []

    for name, current in generations[-1]:
        first = mutate(current, mutation_probability)
        new_generation.append((name, first))
        print(f"{name} {gen}: {first}")

    if gen in split_generations:
            parent_name, parent_sequence = random.choice(new_generation) #AI-generated
            new_name = f"L{len(new_generation)}"                         #AI-generated  
            new_generation.append((new_name, parent_sequence))
            print(f"Generation {gen}: {new_name} splits from {parent_name}")

    generations.append(new_generation)
    #print (new_generation)