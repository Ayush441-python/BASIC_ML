import multiprocesing
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures import ThreadPoolExecutor
import math
import sys
import time

# Increase the max number of digit for int conversion
sys.set_int_max_str_digits(10000)

# Function to compute factorial of a number
def computer_factorial(number):
    print(f"Computing factorial of {number}")
    result = math.factorial(number)
    print(f"Factorial of {number} is {result}")
    return result

if __name__ =="__main__":
    numbers = [500,600,700]

    start_time = time.time()

    #with multiprocesing.Pool() as pool:
    #    results = pool.map(computer_factorial,numbers)

    #with ProcessPoolExecutor(max_workers=3) as executor:
    #    results = executor.map(computer_factorial,numbers)
    
    with ThreadPoolExecutor(max_workers=3) as executor:
        results = executor.map(computer_factorial,numbers)
    
    end_time = time.time()

    print(f"Results: {results}")
    print(f"Time taken: {end_time - start_time} sec")
