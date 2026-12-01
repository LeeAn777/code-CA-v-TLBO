
import numpy as np
import matplotlib.pyplot as plt
import time
import csv

# =====================================================
# 1. KHOI TAO DU LIEU BAI TOAN
# =====================================================

NUM_STORES = 20

LOWER_BOUND = 0
UPPER_BOUND = 100

# Tao du lieu 20 cua hang co dinh
np.random.seed(42)

stores = np.random.uniform(
    LOWER_BOUND,
    UPPER_BOUND,
    (NUM_STORES, 2)
)


# =====================================================
# 2. HAM MUC TIEU
# =====================================================

def objective_function(position, stores):
    """
    Tinh tong khoang cach Euclid
    tu kho hang den 20 cua hang.
    """

    distances = np.linalg.norm(
        stores - position,
        axis=1
    )

    return np.sum(distances)


# =====================================================
# 3. THUAT TOAN TLBO
# =====================================================

def tlbo(
    stores,
    population_size=30,
    max_iter=500,
    lower_bound=0,
    upper_bound=100,
    seed=None
):

    rng = np.random.default_rng(seed)

    dimension = 2

    # Khoi tao quan the hoc sinh
    population = rng.uniform(
        lower_bound,
        upper_bound,
        (population_size, dimension)
    )

    # Danh gia quan the ban dau
    fitness = np.array([
        objective_function(individual, stores)
        for individual in population
    ])

    # Tim giao vien tot nhat
    best_index = np.argmin(fitness)

    best_position = population[best_index].copy()
    best_fitness = fitness[best_index]

    # Luu lich su hoi tu
    convergence = []

    # =================================================
    # VONG LAP CHINH
    # =================================================

    for iteration in range(max_iter):

        # ---------------------------------------------
        # GIAI DOAN 1: TEACHER PHASE
        # ---------------------------------------------

        # Tinh gia tri trung binh cua quan the
        mean_position = np.mean(
            population,
            axis=0
        )

        # Xac dinh giao vien
        teacher_index = np.argmin(fitness)

        teacher = population[teacher_index].copy()

        # He so day hoc TF = 1 hoac 2
        TF = rng.integers(1, 3)

        for i in range(population_size):

            # Tao vi tri moi
            r = rng.random(dimension)

            new_position = population[i] + r * (
                teacher - TF * mean_position
            )

            # Dam bao vi tri nam trong mien cho phep
            new_position = np.clip(
                new_position,
                lower_bound,
                upper_bound
            )

            # Danh gia vi tri moi
            new_fitness = objective_function(
                new_position,
                stores
            )

            # Neu tot hon thi cap nhat
            if new_fitness < fitness[i]:

                population[i] = new_position
                fitness[i] = new_fitness

        # ---------------------------------------------
        # GIAI DOAN 2: LEARNER PHASE
        # ---------------------------------------------

        for i in range(population_size):

            # Chon ngau nhien mot hoc sinh khac
            j = rng.integers(0, population_size)

            while j == i:
                j = rng.integers(0, population_size)

            r = rng.random(dimension)

            # So sanh ket qua hai hoc sinh
            if fitness[i] < fitness[j]:

                new_position = population[i] + r * (
                    population[i] - population[j]
                )

            else:

                new_position = population[i] + r * (
                    population[j] - population[i]
                )

            # Gioi han toa do
            new_position = np.clip(
                new_position,
                lower_bound,
                upper_bound
            )

            # Danh gia vi tri moi
            new_fitness = objective_function(
                new_position,
                stores
            )

            # Cap nhat neu tot hon
            if new_fitness < fitness[i]:

                population[i] = new_position
                fitness[i] = new_fitness

        # ---------------------------------------------
        # CAP NHAT GIAO VIEN TOT NHAT
        # ---------------------------------------------

        current_best_index = np.argmin(fitness)

        if fitness[current_best_index] < best_fitness:

            best_fitness = fitness[current_best_index]

            best_position = population[
                current_best_index
            ].copy()

        # Luu ket qua moi vong lap
        convergence.append(best_fitness)

    return best_position, best_fitness, convergence


# =====================================================
# 4. CHAY THUC NGHIEM NHIEU LAN
# =====================================================

def run_experiments():

    population_size = 30
    max_iter = 500
    num_runs = 30

    results = []

    best_overall_position = None
    best_overall_fitness = float("inf")
    best_convergence = None

    all_convergence = []

    print("\n========== THUC NGHIEM TLBO ==========")

    for run in range(num_runs):

        start_time = time.perf_counter()

        position, fitness, convergence = tlbo(
            stores=stores,
            population_size=population_size,
            max_iter=max_iter,
            lower_bound=LOWER_BOUND,
            upper_bound=UPPER_BOUND,
            seed=run
        )

        elapsed_time = time.perf_counter() - start_time

        results.append({
            "run": run + 1,
            "x": position[0],
            "y": position[1],
            "total_distance": fitness,
            "time": elapsed_time
        })

        all_convergence.append(convergence)

        if fitness < best_overall_fitness:

            best_overall_fitness = fitness

            best_overall_position = position.copy()

            best_convergence = convergence.copy()

        print(
            f"Lần chạy {run + 1:02d}: "
            f"Tổng khoảng cách = {fitness:.4f} | "
            f"Thời gian = {elapsed_time:.4f}s"
        )

    # =================================================
    # 5. THONG KE KET QUA
    # =================================================

    distances = [
        result["total_distance"]
        for result in results
    ]

    times = [
        result["time"]
        for result in results
    ]

    print("\n========== KET QUA TONG HOP ==========")

    print(
        f"Toa do kho tot nhat: "
        f"({best_overall_position[0]:.4f}, "
        f"{best_overall_position[1]:.4f})"
    )

    print(
        f"Tong khoang cach tot nhat: "
        f"{best_overall_fitness:.4f}"
    )

    print(f"Gia tri trung binh: {np.mean(distances):.4f}")

    print(f"Do lech chuan: {np.std(distances):.4f}")

    print(f"Thoi gian trung binh: {np.mean(times):.4f}s")

    # =================================================
    # 6. LUU KET QUA RA FILE CSV
    # =================================================

    with open(
        "results_tlbo.csv",
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "run",
                "x",
                "y",
                "total_distance",
                "time"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    print("\nDa luu ket qua vao results_tlbo.csv")

    # =================================================
    # 7. VE BIỂU DO VI TRI KHO VA CUA HANG
    # =================================================

    plt.figure(figsize=(9, 7))

    plt.scatter(
        stores[:, 0],
        stores[:, 1],
        color="blue",
        marker="o",
        s=65,
        label="20 cua hang"
    )

    plt.scatter(
        best_overall_position[0],
        best_overall_position[1],
        color="red",
        marker="*",
        s=300,
        label="Kho hang toi uu"
    )

    # Noi kho voi cac cua hang
    for store in stores:

        plt.plot(
            [best_overall_position[0], store[0]],
            [best_overall_position[1], store[1]],
            linestyle="--",
            alpha=0.35
        )

    plt.title("Vi tri kho hang toi uu bang TLBO")

    plt.xlabel("Toa do X")
    plt.ylabel("Toa do Y")

    plt.xlim(LOWER_BOUND, UPPER_BOUND)
    plt.ylim(LOWER_BOUND, UPPER_BOUND)

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig("vi_tri_kho_tlbo.png", dpi=300)

    plt.show()

    # =================================================
    # 8. VE BIỂU DO HOI TU
    # =================================================

    plt.figure(figsize=(9, 6))

    plt.plot(
        best_convergence,
        label="TLBO",
        linewidth=2
    )

    plt.title("Bieu do hoi tu cua thuat toan TLBO")

    plt.xlabel("So vong lap")
    plt.ylabel("Tong khoang cach nho nhat")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig("hoi_tu_tlbo.png", dpi=300)

    plt.show()


# =====================================================
# 9. CHUONG TRINH CHINH
# =====================================================

if __name__ == "__main__":

    print("CAC CUA HANG:")

    for i, store in enumerate(stores):

        print(
            f"Cua hang {i + 1}: "
            f"X = {store[0]:.2f}, "
            f"Y = {store[1]:.2f}"
        )

    run_experiments()
