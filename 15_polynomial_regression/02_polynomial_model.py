# Import required libraries

import matplotlib.pyplot as plt 
import numpy as np

# Independent variable
x = [1, 2, 3, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 21, 22]

# Dependent variable
y = [100, 90, 80, 60, 60, 55, 60, 65, 70, 70, 75, 76, 78, 79, 90, 99, 99, 100]

# Create a third-degree polynomail regression model

my_model = np.poly1d(np.polyfit(x, y, 3))

# Generate 100 evenly spaced points

my_line = np.linspace(1 ,22, 100)

# Display the original data point

plt.scatter(x ,y, label="Actual data")

# Plot the polynomial regression curve 

plt.plot(my_line, my_model(my_line), color="red", label="Polynomial Model")

# Add plot title and axis labels

plt.title("Polynomial regression Model")
plt.xlabel("Independent variable (X)")
plt.ylabel("dependent variable (Y)")

# Display legend and grid lines

plt.legend()
plt.grid(True)

# Display the plot

plt.show()