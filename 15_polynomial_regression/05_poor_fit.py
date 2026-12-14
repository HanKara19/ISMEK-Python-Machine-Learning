# Import required libraries

import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import r2_score

# Independent variable
x = [89, 43, 36, 36, 95, 10, 66, 34, 38, 20, 26, 29, 48, 64, 6, 5, 36, 66, 72, 40]

# Dependent variable
y = [21, 46, 3, 35, 67, 95, 53, 72, 58, 10, 26, 34, 90, 33, 38, 20, 56, 2, 47, 15]

# Create a third-degree regression model

my_model = np.poly1d(np.polyfit(x, y, 3))

# Predict values using the polynomial model

y_pred = my_model(x)

# Calculate the R-squared score

score = r2_score(y, y_pred)

# Display the R-squared score

print("R-squared score", score)

# Generate 100 evenly spaced points
my_line = np.linspace(1, 95, 100)

# Display the original data points
plt.scatter(x, y, label="Actual Data")

# Plot the polynomial regression curve
plt.plot(my_line, my_model(my_line), color="red", label="Polynomial Model")

# Add plot title and axis labels
plt.title("Polynomial Regression - Poor Fit")
plt.xlabel("Independent Variable (X)")
plt.ylabel("Dependent Variable (Y)")

# Display legend and grid lines
plt.legend()
plt.grid(True)

# Display the plot

plt.show()