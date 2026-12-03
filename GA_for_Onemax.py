import numpy as np
import matplotlib.pyplot as plt


#Parameteres
L = 20      #length of each chromosome
N = 50      #Population size
Gmax = 100  #Maximum number of generation
pc = 0.8    #Crossover probability
pm = 0.05   #Mutation probability
k = 2       #Tournament selection size


# Initial Population

population = np.random.randint(0,2, size=(N,L))

#store the best fitness value of each generation
best_fitness_history = [] 


#main GA Loop
for gen in range(Gmax):
    # In the OneMax problem, fitness is the number of 1s
    fitness = np.sum(population,axis=1)

    # Save the best fitness of the current generation
    best_fitness_history.append(np.max(fitness))

    # Check if the optimal solution has been found
    if np.max(fitness) == L:
        print(f'\nReached Optimal solution at generation {gen+1}')
        break


    # Find and save the best individual (Elitism)
    best_id = np.argax(fitness)
    best_individual = population[best_id,:].copy()


    #Create an empty population for the next generation
    new_population = np.zeros((N,L),dtype=int)