import threading
import time

def print_number():
    for i in range(5):
        time.sleep(1.6)
        print(f"Number:{i}")

def print_letter():
    for l in "abcde":
        time.sleep(1.6)
        print(f"Letter:{l}")

# Create two threads
t1 = threading.Thread(target=print_number)  
t2 = threading.Thread(target=print_letter)  


t = time.time()
# Start the thread
t1.start()
t2.start()

# Wait for thread to complete
t1.join()
t2.join()
finished_time = time.time()-t
print(finished_time)