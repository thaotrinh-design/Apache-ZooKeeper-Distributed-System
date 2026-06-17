from kazoo.client import KazooClient
from kazoo.exceptions import NoNodeError
import time

zk = KazooClient(hosts='127.0.0.1:2181')
zk.start()

# Tạo leader node nếu chưa tồn tại
if not zk.exists("/leader"):
    zk.create("/leader", b"Node1")

print("Monitoring leader...")

@zk.DataWatch("/leader")
def watch_leader(data, stat, event):

    if event is not None:
        print("\n================================")
        print("FAILOVER DETECTED")
        print("================================")

        if data:
            print("New Leader:", data.decode())

        print("Time:", time.strftime("%H:%M:%S"))
        print("================================\n")

while True:
    time.sleep(1)