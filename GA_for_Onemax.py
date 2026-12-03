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