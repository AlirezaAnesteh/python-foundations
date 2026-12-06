import sys
import platform

print("Python Environment Check")
print("------------------------")
print("Python Version:", sys.version)
print("Platform Version:", platform.python_version())
print("Environment is working successfully!")


def summ(a ,b):
    sum=a + b
    return sum
summ (5 ,3)
