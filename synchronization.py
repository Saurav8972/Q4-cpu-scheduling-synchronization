import threading

counter = 0
barrier = threading.Barrier(2)


def unsynchronized():
    global counter

    temp = counter
    barrier.wait()
    counter = temp + 1


threads = []

for i in range(2):
    t = threading.Thread(target=unsynchronized)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Counter after unsynchronized version:", counter)


counter = 0
lock = threading.Lock()


def synchronized():
    global counter

    with lock:
        temp = counter
        counter = temp + 1


threads = []

for i in range(2):
    t = threading.Thread(target=synchronized)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Counter after synchronized version:", counter)
