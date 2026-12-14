# Import required libraries

import matplotlib.pyplot as plt
import numpy as np

# Independent variable
x = [1, 2, 3, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 21, 22]

# Dependent variable
y = [100, 90, 80, 60, 60, 55, 60, 65, 70, 70, 75, 76, 78, 79, 90, 99, 99, 100]

# Create a third-degree polynomial regression model

my_model = np.poly1d(np.polyfit(x ,y ,3))

# Predict the speed at hour 17

speed = my_model(17)

# Display the predicted speed

print("Predicted Speed", speed)

# Generated 100 evenly spaced points

my_line = np.linspace(1, 22, 100)

# Display the original data points
plt.scatter(x, y, label="Actual Data")

# Plot the polynomial regression curve
plt.plot(my_line, my_model(my_line), color="red", label="Polynomial Model")

# Highlight the predicted value
plt.scatter(17, speed, color="green", s=100, label="Predicted Value")

# Add plot title and axis labels
plt.title("Polynomial Regression - Prediction")
plt.xlabel("Hour")
plt.ylabel("Speed")

# Display legend and grid lines
plt.legend()
plt.grid(True)

# Display the plot
plt.show()