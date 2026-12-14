# Polynomial Regression - Data Visualization

import matplotlib.pyplot as plt

# Independent variable
x = [1, 2, 3, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 21, 22]

# Dependent variable
y = [100, 90, 80, 60, 60, 55, 60, 65, 70, 70, 75, 76, 78, 79, 90, 99, 99, 100]

# Create a scatter plot
plt.scatter(x, y)

# Add chart title and axis labels
plt.title("Polynomial Regression - Data Visualization")
plt.xlabel("Independent Variable (X)")
plt.ylabel("Dependent Variable (Y)")

# Display grid lines

plt.grid(True)

# Display the plot
plt.show()