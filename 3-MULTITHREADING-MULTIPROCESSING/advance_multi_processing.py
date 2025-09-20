from concurrent.futures import ProcessPoolExecutor
import time

def sq_no(number):
        time.sleep(1)
        print(f"Square of {number}: {number*number}")

numbers = [1,2,3,4,5,6,7,8,9,0]
if __name__ =="__main__":
    with ProcessPoolExecutor(max_workers=3) as executor:
        results = executor.map(sq_no,numbers)


    for result in results:
        print(result)