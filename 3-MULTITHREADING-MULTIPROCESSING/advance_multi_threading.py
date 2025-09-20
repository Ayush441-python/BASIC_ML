from concurrent.futures import ThreadPoolExecutor
import time

def print_number(number):
    time.sleep(1)
    return f"number: {number}"

numbers =[1, 2, 3, 4, 5,12,234,42,42,5423,56,254,2,63,3,562,53,7,34,563,5,2,5,23,2,356,23,6,3,4,7,89,96,4,3]

with ThreadPoolExecutor(max_workers=3) as executor:
    results = executor.map(print_number,numbers)
# Yaha ek sath 3 threads me kam ho raha hai isliye fast hai
for result in results:
    print(result)



