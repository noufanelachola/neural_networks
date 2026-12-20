import math

class Neuron:
    def __init__(self, weight, bias, activation):
        self.weight = weight
        self.bias = bias
        self.activation = activation

    def forward(self, input):
        output = self.weight * input + self.bias
        return self.activation(output)

def step(z):
    return 1 if z >= 0 else 0


def sigmoid(z):
    # outputs in between 0 and 1
    return 1 / (1 + math.exp(-z))

def relu(z):
    return max(0, z)


neuron1 = Neuron(2, 1, step)
neuron2 = Neuron(2, 1, sigmoid)
neuron3 = Neuron(2, 1, relu)

print("Step output:", neuron1.forward(3))
print("Sigmoid output:", neuron2.forward(3))
print("ReLU output:", neuron3.forward(3))