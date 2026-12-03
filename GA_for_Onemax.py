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
    best_id = np.argmax(fitness)
    best_individual = population[best_id,:].copy()


    #Create an empty population for the next generation
    new_population = np.zeros((N,L),dtype=int)



    #Tournament Selection
    for i in range(N):

        # Randomly select k individuals from the population
        id = np.random.choice(N,k, replace=False)

        # Get the fitness values of selected individuals
        tournament_fitness = fitness[id]

        #Select the individual with the highest fitness
        winner_id = np.argmax(tournament_fitness)

        #Add the winner to the new population
        new_population[i,:] = population[id[winner_id],:]

    # Replace the old population with the selected individuals
    population = new_population


    #Single_point Crossover
    for i in range(0,N-1,2):
        if np.random.rand() < pc:
            #Randomly select a crossover point
            cross_point = np.random.randint(1,L)
            #Save the chromosome parts after the crossover point 
            temp1 = population[i,cross_point:].copy()
            temp2 = population[i+1,cross_point:].copy()

            #Exchange the chromosome segments between two parents
            population[i,cross_point:] = temp2
            population[i+1,cross_point:] = temp1


    #Bit-Flip Mutation
    for i in range(N):
        for j in range(L):
            # Flip the bit with probability pm (0 to 1 or 1 to 0)
            if np.random.rand() < pm:
                population[i,j] = 1-population[i,j]


    #Preserve the best individual from the previous generation
    #to prevent losing the best solution
    population[0,:] = best_individual


#Calculate fitness values of the final population        
fitness = np.sum(population,axis=1)

#Find the best individual in the final population
best_id = np.argmax(fitness)
best_string = population[best_id,:]

print('\nFinal Result')
print(f'best chromosome:{''.join(map(str,best_string))}')
print(f'final fitness value: {np.max(fitness)}')



plt.figure(figsize=(8,5))
# Plot the best fitness value across generations
plt.plot(
    range(1,len(best_fitness_history)+1),
    best_fitness_history,
    'b-',
    linewidth = 2
    )
plt.xlabel("Generation")
plt.ylabel("Best Fitness")
plt.title("Ga for Onemax")
plt.grid(True)
plt.show()