import threading
import time

def cpu_task(n):
    return sum(i * i for i in range(n))


def threaded_work():
    start = time.time()
    threads = [threading.Thread(target=cpu_task, args=(10**7,)) for _ in range(4)]
    for t in threads: t.start()
    for t in threads: t.join()
    print(f"Time: {time.time() - start:.2f}s")


import sysconfig
print(f"GIL Disabled - {sysconfig.get_config_var('Py_GIL_DISABLED') == 1}")
threaded_work()