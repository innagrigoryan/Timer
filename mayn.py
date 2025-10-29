import time

def start_stopwatch():
    start_time = time.time()
    input("stopwatcg")
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(elapsed_time)
print("welcome to tje python stopwatch")

while True:
    print("\nOptions:  ")
    print("1. start stopwatch")
    print("2. exit ")

    choice  =input("enter your choice (1-2) ")
    if choice == "1":
       start_stopwatch()
    else:
        break




