class LearnableNeuron:
    def __init__(self, num_inputs, learning_rate=0.1):
        # Initialize weights and bias with arbitrary small starting values
        self.weights = [0.5 for _ in range(num_inputs)]
        self.bias = 0.0
        self.lr = learning_rate

    def forward(self, inputs):
        # Step 1: Calculate the weighted sum (Inputs * Weights + Bias)
        weighted_sum = sum(i * w for i, w in zip(inputs, self.weights)) + self.bias
        
        # Step 2: Apply an activation function (Linear activation here for simplicity)
        return weighted_sum

    def train(self, inputs, target_output):
        # Step 3: Make a prediction
        prediction = self.forward(inputs)
        
        # Step 4: Calculate the error (How far off are we?)
        error = target_output - prediction
        
        # Step 5: Gradient Descent (Update weights and bias based on the error)
        # If error is positive, weights increase. If negative, they decrease.
        for i in range(len(self.weights)):
            self.weights[i] += self.lr * error * inputs[i]
            
        self.bias += self.lr * error
        
        return abs(error) # Return Mean Squared Error for tracking

# --- Let's test the neuron ---
# Goal: Teach the neuron to solve a simple math relationship: Output = (Input1 * 2) + Input2
# This means the ideal weights should become [2.0, 1.0] and bias [0.0]

# Training Dataset: [Input1, Input2] -> Target Output
dataset = [
    ([6, 9], 9), ([7, 8], 16), ([4, 9], -9), ([9, 7], 28), ([5, 8], 0), 
    ([3, 7], -14), ([8, 9], 27), ([6, 7], 7), ([2, 9], -27), ([7, 5], 10), 
    ([1, 8], -32), ([9, 4], 16), ([4, 5], -5), ([8, 6], 18), ([3, 9], -18), 
    ([6, 5], 5), ([7, 9], 18), ([2, 8], -24), ([8, 4], 12), ([9, 9], 36), 
    ([5, 4], 0), ([1, 9], -36), ([6, 8], 8), ([4, 7], -7), ([8, 8], 24), 
    ([3, 5], -10), ([7, 7], 14), ([2, 6], -18), ([9, 5], 20), ([5, 9], 0), 
    ([1, 7], -28), ([6, 6], 6), ([4, 6], -6), ([8, 5], 15), ([3, 6], -12), 
    ([7, 6], 12), ([2, 7], -21), ([9, 6], 24), ([5, 7], 0), ([1, 6], -24), 
    ([6, 4], 4), ([4, 4], -4), ([8, 7], 21), ([3, 4], -8), ([7, 4], 8), 
    ([2, 5], -15), ([9, 8], 36), ([5, 6], 0), ([1, 5], -20), ([6, 3], 3), 
    ([4, 8], -4), ([8, 3], 9), ([3, 8], -16), ([7, 3], 6), ([2, 4], -12), 
    ([9, 3], 16), ([5, 5], 0), ([1, 4], -16), ([6, 2], 2), ([4, 3], -3), 
    ([8, 2], 6), ([3, 3], -6), ([7, 2], 4), ([2, 3], -9), ([9, 2], 8), 
    ([5, 3], 0), ([1, 3], -12), ([6, 1], 1), ([4, 2], -2), ([8, 1], 3), 
    ([3, 2], -4), ([7, 1], 2), ([2, 2], -6), ([9, 1], 4), ([5, 2], 0), 
    ([1, 2], -8), ([6, 8], 8), ([4, 1], -1), ([7, 9], 18), ([3, 1], -2), 
    ([6, 9], 9), ([2, 1], -3), ([8, 9], 27), ([5, 1], 0), ([1, 1], -4), 
    ([9, 7], 28), ([3, 9], -18), ([7, 8], 16), ([2, 9], -27), ([8, 8], 24), 
    ([4, 9], -9), ([6, 7], 7), ([1, 9], -36), ([9, 9], 36), ([5, 8], 0), 
    ([3, 7], -14), ([7, 5], 10), ([2, 8], -24), ([8, 6], 18), ([4, 5], -5)
]



neuron = LearnableNeuron(num_inputs=2, learning_rate=0.01)

print("Starting training...")
for epoch in range(100):
    total_loss = 0
    for inputs, target in dataset:
        loss = neuron.train(inputs, target)
        total_loss += loss
    
    # Print progress every 20 steps
    if epoch % 20 == 0:
        print(f"Epoch {epoch} | Total Error: {total_loss:.4f} | Weights: {[round(w, 2) for w in neuron.weights]} | Bias: {neuron.bias:.2f}")

print("\nTraining Complete!")
print(f"Final learned weights: {[round(w, 2) for w in neuron.weights]}")
print(f"Final learned bias: {neuron.bias:.2f}")

# Predict on completely unseen data
test_input = [3, 7] # Expected answer: (4*2) + 5 = 13
print(f"Prediction for input {test_input}: {neuron.forward(test_input):.2f}")
