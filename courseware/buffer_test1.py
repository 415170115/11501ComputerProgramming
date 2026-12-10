import time

print("Start")

for i in range(5):
    print(i, end=" ", flush=True)
    time.sleep(1)

print("\nEnd")