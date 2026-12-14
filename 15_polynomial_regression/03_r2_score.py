# Import required libraries
import numpy as np 
from sklearn.metrics import r2_score

# Independent variable
x = [1, 2, 3, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 21, 22]

# Dependent variable
y = [100, 90, 80, 60, 60, 55, 60, 65, 70, 70, 75, 76, 78, 79, 90, 99, 99, 100]

# Create a third-degree polynomial regression model

my_model = np.poly1d(np.polyfit(x ,y, 3))

# Predict values using the polynomial model

y_pred = my_model(x)

# Calculate the R-squared score

score = r2_score(y, y_pred)

# Display R-squared score

print("R-squared score", score)