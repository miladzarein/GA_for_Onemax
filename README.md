# Genetic Algorithm for OneMax Problem

## Overview

This project implements a Genetic Algorithm (GA) to solve the **OneMax Problem**, a classic optimization problem commonly used to study and evaluate evolutionary algorithms.

The goal is to find a binary chromosome of length 20 containing the maximum possible number of 1s.

The optimal solution is a chromosome consisting entirely of 1s, with a maximum fitness value of 20.

## Problem Definition

The OneMax problem is a simple binary optimization problem.

- Each individual is represented by a binary chromosome.
- Each gene can have a value of either 0 or 1.
- The fitness function counts the number of 1s in a chromosome.
- The objective is to maximize the fitness value.

**Fitness Function:**

[
f(x)=\sum\_{i=1}^{L}x_i
]

Where:

- (L) is the chromosome length.
- (x_i \in {0,1}) represents each gene.

## Genetic Algorithm Components

The following Genetic Algorithm components are implemented in this project:

### 1. Population Initialization

A random binary population is generated using NumPy.

### 2. Fitness Evaluation

The fitness of each individual is calculated by counting the number of 1s in its chromosome.

### 3. Selection – Tournament Selection

Two individuals are randomly selected from the population, and the individual with the higher fitness is selected as a parent.

### 4. Crossover – Single-Point Crossover

Two parent chromosomes exchange their genetic information after a randomly selected crossover point.

Crossover is performed according to the crossover probability.

### 5. Mutation – Bit-Flip Mutation

Each gene has a predefined probability of mutation.

When mutation occurs:

- 0 changes to 1.
- 1 changes to 0.

### 6. Elitism

The best individual from the current generation is preserved and transferred to the next generation.

This helps prevent the loss of the best solution found so far.

## Algorithm Parameters

| Parameter | Value | Description                   |
| --------- | ----: | ----------------------------- |
| L         |    20 | Chromosome length             |
| N         |    50 | Population size               |
| Gmax      |   100 | Maximum number of generations |
| pc        |   0.8 | Crossover probability         |
| pm        |  0.05 | Mutation probability          |
| k         |     2 | Tournament selection size     |

## Technologies Used

- Python
- NumPy
- Matplotlib

## Project Structure

```text
GA_for_Onemax/
│
├── GA_for_Onemax.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/miladzarein/GA_for_Onemax.git
```

Navigate to the project directory:

```bash
cd GA_for_Onemax
```

(Optional) Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```bash
.\venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Run the Python script:

```bash
python GA_for_Onemax.py
```

The program will:

1. Initialize a random population.
2. Evaluate the fitness of individuals.
3. Apply selection, crossover, and mutation.
4. Preserve the best individual using elitism.
5. Stop when the optimal solution is found or the maximum number of generations is reached.
6. Display the best chromosome and its fitness value.
7. Plot the best fitness history across generations.

## Example Output

```text
Reached optimal solution at generation ...

Final Result
Best chromosome: 11111111111111111111
Final fitness value: 20
```

*Note: The generation at which the optimal solution is found may vary between runs because the initial population and genetic operations are randomized.*

## Visualization

The algorithm plots the best fitness value across generations to illustrate the optimization process and the progress toward the optimal solution.

<img width="786" height="492" alt="2" src="https://github.com/user-attachments/assets/ae8a5299-6ece-4d5f-b761-c07336b96c78" />

##

## Author

**Milad Zarein**

GitHub: [@miladzarein](https://github.com/miladzarein)
