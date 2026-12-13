import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

# 1. Load the handwritten digit dataset
digits = load_digits()

X = digits.data.astype(np.float64) / 16.0
y = digits.target

# Convert labels into one-hot encoded values
y_one_hot = np.eye(10)[y]

# 2. Split the data into training and testing sets
X_train, X_test, y_train, y_test, labels_train, labels_test = (
    train_test_split(
        X,
        y_one_hot,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )
)

# 3. Initialize network parameters
np.random.seed(42)

input_size = 64
hidden_size = 32
output_size = 10

W1 = np.random.randn(input_size, hidden_size) * np.sqrt(2 / input_size)
b1 = np.zeros((1, hidden_size))

W2 = np.random.randn(hidden_size, output_size) * np.sqrt(1 / hidden_size)
b2 = np.zeros((1, output_size))

learning_rate = 0.1
epochs = 1000

loss_history = []

# 4. Train the neural network
for epoch in range(epochs):

    # Forward propagation
    Z1 = X_train @ W1 + b1
    A1 = np.maximum(0, Z1)  # ReLU activation

    Z2 = A1 @ W2 + b2

    # Softmax activation
    Z2_shifted = Z2 - np.max(Z2, axis=1, keepdims=True)
    exp_scores = np.exp(Z2_shifted)
    A2 = exp_scores / np.sum(exp_scores, axis=1, keepdims=True)

    # Cross-entropy loss
    loss = -np.mean(
        np.sum(y_train * np.log(A2 + 1e-12), axis=1)
    )

    loss_history.append(loss)

    # Backpropagation
    m = X_train.shape[0]

    dZ2 = (A2 - y_train) / m
    dW2 = A1.T @ dZ2
    db2 = np.sum(dZ2, axis=0, keepdims=True)

    dA1 = dZ2 @ W2.T
    dZ1 = dA1 * (Z1 > 0)

    dW1 = X_train.T @ dZ1
    db1 = np.sum(dZ1, axis=0, keepdims=True)

    # Update weights and biases
    W2 -= learning_rate * dW2
    b2 -= learning_rate * db2

    W1 -= learning_rate * dW1
    b1 -= learning_rate * db1

    if (epoch + 1) % 100 == 0:
        print(
            f"Epoch {epoch + 1}/{epochs}, "
            f"Loss: {loss:.4f}"
        )

# 5. Make predictions on test data
Z1_test = X_test @ W1 + b1
A1_test = np.maximum(0, Z1_test)

Z2_test = A1_test @ W2 + b2
Z2_test -= np.max(Z2_test, axis=1, keepdims=True)

exp_test = np.exp(Z2_test)
probabilities = exp_test / np.sum(
    exp_test, axis=1, keepdims=True
)

predictions = np.argmax(probabilities, axis=1)

# 6. Calculate test accuracy
accuracy = np.mean(predictions == labels_test) * 100

print("\nTraining completed!")
print(f"Test Accuracy: {accuracy:.2f}%")

# 7. Plot training loss
plt.figure(figsize=(8, 5))
plt.plot(loss_history)
plt.title("Neural Network Training Loss")
plt.xlabel("Epoch")
plt.ylabel("Cross-Entropy Loss")
plt.grid(True)
plt.tight_layout()
plt.show()

# 8. Display sample predictions
plt.figure(figsize=(10, 5))

for i in range(10):
    plt.subplot(2, 5, i + 1)
    plt.imshow(
        X_test[i].reshape(8, 8),
        cmap="gray_r",
        interpolation="nearest"
    )
    plt.title(
        f"Actual: {labels_test[i]}\n"
        f"Predicted: {predictions[i]}"
    )
    plt.axis("off")

plt.suptitle("Handwritten Digit Recognition")
plt.tight_layout()
plt.show()