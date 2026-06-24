import torch as pt
import matplotlib.pyplot as plt

# Input data
x = pt.tensor([0, 1, 2, 3, 4, 5, 6, 7.])
# Output data with some noise
y = -0.5 * x + 1.5 + pt.normal(mean=pt.zeros(8), std=0.2)

# Initial parameters
m = pt.tensor([-0.6], requires_grad=True)
b = pt.tensor([-0.3], requires_grad=True)

# Optimizer
optimizer = pt.optim.SGD([m, b], lr=0.01)

# Lists to store values for plotting
m_values, b_values, cost_values = [], [], []

# Training loop
for epoch in range(1000):
    # Predicted values
    y_pred = m * x + b
    # Mean Squared Error
    loss = pt.mean((y - y_pred) ** 2)
    
    # Backpropagation
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    
    # Store values for plotting
    m_values.append(m.item())
    b_values.append(b.item())
    cost_values.append(loss.item())

# Plotting the cost function
plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)
plt.plot(range(1000), cost_values, label='Cost')
plt.xlabel('Epoch')
plt.ylabel('Cost')
plt.title('Cost Function')
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(range(1000), m_values, label='m')
plt.plot(range(1000), b_values, label='b')
plt.xlabel('Epoch')
plt.ylabel('Parameter Value')
plt.title('Parameter Updates')
plt.legend()

plt.tight_layout()
plt.show()
