from logger import logging

def add(a,b):
    logging.debug("The addition is taken place")
    return a+b

logging.debug("The addtion functio is called")
x = add(12,6)
print(x)
