import multiprocessing
import time

def sq_no():
    for i in range(5):
        time.sleep(1)
        print(f"Square of {i}: {i*i}")

def cube_no():
    for i in range(5):
        time.sleep(1.5)
        print(f"Cube of {i}: {i*i*i}")

if __name__ == "__main__":
    # Create two processes
    p1 = multiprocessing.Process(target=sq_no)
    p2 = multiprocessing.Process(target=cube_no)


    t = time.time()
    # Start the process
    p1.start()
    p2.start()

    # Wait for the process to complete
    p1.join()
    p1.join()
    finished_time = time.time()-t
    print(finished_time)