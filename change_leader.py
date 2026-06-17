from kazoo.client import KazooClient

zk = KazooClient(hosts='127.0.0.1:2181')
zk.start()

zk.set("/leader", b"Node2")

print("Leader changed to Node2")

zk.stop()