# # import time

# # def task():
# #     sum = 0
# #     for i in range(100_000_000):
# #         sum += i

# # start = time.time()
# # task()
# # task()
# # print("Time taken:", time.time() - start)

# from multiprocessing import Process
# import time

# def task():
#     print("Task started")
#     time.sleep(2)

# if __name__ == "__main__":
#     p1 = Process(target=task)
#     p2 = Process(target=task)

#     p1.start()
#     p2.start()

#     p1.join()
#     p2.join()

#     print("Done")

from multiprocessing import Process
import time

def compute():
    sum = 0
    for i in range(100_000_000):
        sum += i

start = time.time()

if __name__ == "__main__":
    p1 = Process(target=compute)
    p2 = Process(target=compute)

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("Time taken:", time.time() - start)