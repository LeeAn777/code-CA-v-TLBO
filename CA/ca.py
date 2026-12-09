    
import numpy as np
import matplotlib.pyplot as plt
import time

from data import stores


# ==========================================
# 1. CA PARAMETERS
# ==========================================

POPULATION_SIZE = 50
MAX_GENERATIONS = 500
ACCEPTANCE_RATIO = 0.2
NUM_RUNS = 30

LOWER_BOUND = 0
UPPER_BOUND = 100

DIMENSION = 2


# ==========================================
# 2. OBJECTIVE FUNCTION
# ==========================================

def objective(position):
    distances = np.sqrt(
        (stores[:, 0] - position[0]) ** 2
        + (stores[:, 1] - position[1]) ** 2
    )

    return np.sum(distances)


# ==========================================
# 3. CULTURAL ALGORITHM
# ==========================================

def cultural_algorithm(seed=None):

    rng = np.random.default_rng(seed)

    # Initialize population
    population = rng.uniform(
        LOWER_BOUND,
        UPPER_BOUND,
        (POPULATION_SIZE, DIMENSION)
    )

    fitness = np.array([
        objective(individual) for individual in population
    ])

    # Best solution
    best_index = np.argmin(fitness)
    best_position = population[best_index].copy()
    best_fitness = fitness[best_index]

    history = []

    elite_size = 2
    accepted_size = max(
        2, int(POPULATION_SIZE * ACCEPTANCE_RATIO)
    )

    # Main loop
    for generation in range(MAX_GENERATIONS):

        # ----------------------------------
        # Acceptance Function
        # Select the best individuals
        # ----------------------------------

        sorted_indices = np.argsort(fitness)

        accepted_indices = sorted_indices[:accepted_size]

        accepted_population = population[accepted_indices]

        accepted_fitness = fitness[accepted_indices]

        # ----------------------------------
        # Update Belief Space
        # ----------------------------------

        belief_mean = np.mean(
            accepted_population, axis=0
        )

        belief_std = np.std(
            accepted_population, axis=0
        )

        normative_min = np.min(
            accepted_population, axis=0
        )

        normative_max = np.max(
            accepted_population, axis=0
        )

        situational_best = accepted_population[0].copy()

        # Update global best
        if accepted_fitness[0] < best_fitness:
            best_fitness = accepted_fitness[0]
            best_position = situational_best.copy()

        # ----------------------------------
        # Influence Function
        # Generate new individuals
        # using Belief Space
        # ----------------------------------

        new_population = []

        # Keep elite individuals
        new_population.append(best_position.copy())

        new_population.append(situational_best.copy())

        while len(new_population) < POPULATION_SIZE:

            if rng.random() < 0.7:

                # Learn from the best accepted individuals
                center = situational_best

            else:

                # Learn from collective knowledge
                center = belief_mean

            # Decrease mutation over generations
            mutation_rate = 1 - generation / MAX_GENERATIONS

            mutation_scale = np.maximum(
                belief_std * mutation_rate,
                0.5
            )

            candidate = center + rng.normal(
                0, mutation_scale, DIMENSION
            )

            # Use normative knowledge
            if rng.random() < 0.3:

                candidate = rng.uniform(
                    normative_min,
                    normative_max
                )

            # Keep solution within search boundaries
            candidate = np.clip(
                candidate,
                LOWER_BOUND,
                UPPER_BOUND
            )

            new_population.append(candidate)

        population = np.array(new_population)

        # Evaluate new population
        fitness = np.array([
            objective(individual) for individual in population
        ])

        # Update global best
        current_best_index = np.argmin(fitness)

        if fitness[current_best_index] < best_fitness:

            best_fitness = fitness[current_best_index]

            best_position = population[
                current_best_index
            ].copy()

        history.append(best_fitness)

    return best_position, best_fitness, history


# ==========================================
# 4. EXPERIMENT
# ==========================================

def run_experiment():

    print("=" * 55)
    print("       CULTURAL ALGORITHM - WAREHOUSE")
    print("=" * 55)

    print("\nNumber of stores:", len(stores))
    print("Population size:", POPULATION_SIZE)
    print("Maximum generations:", MAX_GENERATIONS)
    print("Number of runs:", NUM_RUNS)

    all_results = []
    all_positions = []
    all_histories = []

    start_time = time.perf_counter()

    # Run CA multiple times
    for run in range(NUM_RUNS):

        position, fitness, history = cultural_algorithm(
            seed=run
        )

        all_results.append(fitness)
        all_positions.append(position)
        all_histories.append(history)

        print(
            f"Run {run + 1:02d}: "
            f"Best distance = {fitness:.4f}"
        )

    execution_time = time.perf_counter() - start_time

    # Statistics
    all_results = np.array(all_results)

    best_run_index = np.argmin(all_results)

    best_position = all_positions[best_run_index]

    best_distance = all_results[best_run_index]

    average_distance = np.mean(all_results)

    std_distance = np.std(all_results)

    # ======================================
    # 5. PRINT RESULTS
    # ======================================

    print("\n" + "=" * 55)
    print("              EXPERIMENT RESULTS")
    print("=" * 55)

    print(
        f"Best warehouse position: "
        f"({best_position[0]:.4f}, {best_position[1]:.4f})"
    )

    print(f"Best total distance: {best_distance:.4f}")

    print(f"Average distance: {average_distance:.4f}")

    print(f"Standard deviation: {std_distance:.4f}")

    print(f"Execution time: {execution_time:.4f} seconds")

    print("=" * 55)

    # Save results to text file
    with open("ca_results.txt", "w", encoding="utf-8") as file:

        file.write("CULTURAL ALGORITHM RESULTS\n")

        file.write(f"Number of stores: {len(stores)}\n")

        file.write(f"Number of runs: {NUM_RUNS}\n")

        file.write(
            f"Best position: ({best_position[0]:.4f}, "
            f"{best_position[1]:.4f})\n"
        )

        file.write(f"Best distance: {best_distance:.4f}\n")

        file.write(f"Average distance: {average_distance:.4f}\n")

        file.write(f"Standard deviation: {std_distance:.4f}\n")

        file.write(f"Execution time: {execution_time:.4f} seconds\n")

    # ======================================
    # 6. CONVERGENCE GRAPH
    # ======================================

    plt.figure(figsize=(10, 6))

    plt.plot(
       all_histories[best_run_index],
    label="Cultural Algorithm",
    linewidth=2,
    color="blue"
    )

    plt.xlabel("Generation")

    plt.ylabel("Best Total Distance")

    plt.title("CA Convergence Curve")

    plt.legend()

    plt.grid(True)

    plt.tight_layout()

    plt.savefig("ca_convergence.png", dpi=300)

    # ======================================
    # 7. WAREHOUSE LOCATION GRAPH
    # ======================================

    plt.figure(figsize=(9, 7))

    plt.scatter(
        stores[:, 0],
        stores[:, 1],
        color="blue",
        label="20 Stores",
        s=60
    )

    plt.scatter(
        best_position[0],
        best_position[1],
        color="red",
        marker="*",
        s=250,
        label="Optimal Warehouse"
    )

    for i, store in enumerate(stores):

        plt.plot(
            [best_position[0], store[0]],
            [best_position[1], store[1]],
            color="gray",
            alpha=0.35
        )

        plt.text(
            store[0] + 1,
            store[1] + 1,
            str(i + 1),
            fontsize=8
        )

    plt.xlabel("X Coordinate")

    plt.ylabel("Y Coordinate")

    plt.title("Optimal Warehouse Location - CA")

    plt.legend()

    plt.grid(True)

    plt.xlim(0, 105)

    plt.ylim(0, 105)

    plt.tight_layout()

    plt.savefig("ca_warehouse.png", dpi=300)

    plt.show()


# ==========================================
# 8. MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    run_experiment()
