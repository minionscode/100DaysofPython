# import threading
# import time

# def task():
#     time.sleep(2)
#     print("Task done")

# def timer(t1, t2):
#     start = time.time()
#     t1.start()
#     t2.start()
#     t1.join()
#     t2.join()
#     print("Hello")
#     end = time.time()
#     print("Time taken", end - start)

# t1 = threading.Thread(target=task)
# t2 = threading.Thread(target=task)

# timer(t1, t2)

import threading
import time

count = 0
lock = threading.Lock()

def increment():
    global count
    for _ in range(100000):
        with lock:
            temp = count
            time.sleep(0)
            count = temp + 1

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()

t1.join()
t2.join()

print(count)