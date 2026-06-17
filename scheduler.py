from kazoo.client import KazooClient

zk = KazooClient(hosts='127.0.0.1:2181')
zk.start()

# Tạo node /tasks nếu chưa có
if not zk.exists("/tasks"):
    zk.create("/tasks")

# Thêm 3 công việc
for i in range(1, 4):
    task_path = f"/tasks/task{i}"

    if not zk.exists(task_path):
        zk.create(task_path, f"Task {i}".encode())

print("Tasks created successfully!")

# Hiển thị danh sách task
tasks = zk.get_children("/tasks")

print("\nCurrent tasks:")

for task in tasks:
    data, stat = zk.get(f"/tasks/{task}")
    print(f"{task} -> {data.decode()}")

zk.stop()