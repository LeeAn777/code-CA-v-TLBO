import numpy as np

# =====================================
# 1. KHAI BÁO THAM SỐ & TẠO DỮ LIỆU
# =====================================
NUM_STORES = 20
LOWER_BOUND = 0
UPPER_BOUND = 100

np.random.seed(42)
stores = np.random.uniform(LOWER_BOUND, UPPER_BOUND, size=(NUM_STORES, 2))


# =====================================
# 2. HÀM TÍNH TỔNG KHOẢNG CÁCH (MỤC TIÊU)
# =====================================
def objective_function(position):
    """Tính tổng khoảng cách Euclid từ kho hàng đến 20 cửa hàng."""
    distances = np.linalg.norm(stores - position, axis=1)
    return np.sum(distances)


# =====================================
# 3. KIỂM TRA DỮ LIỆU & CHẠY THỬ
# =====================================
print("TỌA ĐỘ 20 CỬA HÀNG:")
for idx, (x, y) in enumerate(stores, start=1):
    print(f"Cửa hàng {idx:2d}: x = {x:6.2f}, y = {y:6.2f}")

test_position = np.array([50.0, 50.0])
total_dist = objective_function(test_position)

print("\nKIỂM TRA HÀM MỤC TIÊU:")
print(f"Vị trí kho thử nghiệm: ({test_position[0]}, {test_position[1]})")
print(f"Tổng khoảng cách: {total_dist:.2f}")