class Neuron:
    def __init__(self, weight, bias):
        self.weight = weight
        self.bias = bias

    def forward(self, input, activation):
        output = self.weight * input + self.bias
        return activation(output)


neuron1 = Neuron(weight=2, bias=1)
output = neuron1.forward(3)

print("Neuron output:", output)
