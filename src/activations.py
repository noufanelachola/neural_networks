import math

def step(z):
    return 1 if z >= 0 else 0


def sigmoid(z):
    # outputs in between 0 and 1
    return 1 / (1 + math.exp(-z))

def relu(z):
    return max(0, z)


values = [-5, -2, 0, 2, 5]

for z in values:
    print("Input:", z)
    print("Step:", step(z))
    print("Sigmoid:", round(sigmoid(z), 4))
    print("ReLU:", relu(z))
    print()
