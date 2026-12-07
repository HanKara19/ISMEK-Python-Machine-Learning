 
# Matplotlib - Data Visualization Fundamentals

## Overview

Matplotlib is a Python library used for data visualization.

It allows developers and data scientists to create
different types of charts and graphs to understand
patterns, trends, and relationships in data.

## Topics Covered

- Line plots
- Scatter plots
- Linear functions
- Nonlinear functions
- Multiple plots
- Plot customization
- Labels and legends
- Sine and cosine functions

## 1. Importing Matplotlib

```python
import matplotlib.pyplot as plt
import numpy as np
```

The pyplot module provides functions for creating
and customizing visualizations.

## 2. Creating a Figure

```python
plt.figure(figsize=(6, 4))
```

The figure represents the drawing area.

The figsize parameter defines the width and height
of the figure in inches.

## 3. Line Plot

The plot() function creates a line chart by connecting
data points.

```python
x = [0, 1, 2, 3]
y = [0, 2, 4, 6]

plt.plot(x, y)
plt.show()
```

Line plots are commonly used for:

- Mathematical functions
- Time series
- Trends
- Continuous data

## 4. Linear Functions

NumPy can be used to generate values for
mathematical functions.

```python
x = np.arange(10)
y = 2 * x + 3

plt.plot(x, y)
plt.show()
```

Examples of linear functions:

- y = 2x
- y = -3x
- y = 4x - 2
- y = 2x + 3

## 5. Nonlinear Functions

Nonlinear functions do not produce straight lines.

```python
x = np.arange(100) / 10
y = np.sin(x)

plt.plot(x, y)
plt.show()
```

Common examples include:

- Quadratic functions
- Sine functions
- Cosine functions

NumPy trigonometric functions use radians.

## 6. Multiple Lines

Multiple lines can be displayed on the same graph.

```python
x = np.arange(6)

plt.plot(x, 2 * x, label="Linear")
plt.plot(x, x ** 2, label="Quadratic")

plt.legend()
plt.show()
```

The label parameter defines the name of each line.

The legend() function displays these labels.

## 7. Scatter Plot

The scatter() function displays individual data points.

```python
x = np.arange(7)
y = 2 * x

plt.scatter(x, y)
plt.show()
```

Scatter plots are useful for analyzing:

- Relationships between variables
- Data distributions
- Clusters
- Outliers

## 8. Plot Customization

### Line Plot Parameters

| Parameter | Description |
| --- | --- |
| color | Line color |
| linestyle | Line style |
| marker | Marker shape |
| markersize | Marker size |
| alpha | Opacity |
| label | Legend label |

### Scatter Plot Parameters

| Parameter | Description |
| --- | --- |
| color | Point color |
| s | Marker area |
| edgecolors | Marker border color |
| linewidths | Marker border width |
| alpha | Opacity |
| label | Legend label |

## 9. Titles and Labels

```python
plt.title("My Graph")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.grid(True)
plt.legend()
```

These functions improve graph readability.

## 10. Line Plot vs Scatter Plot

| Line Plot | Scatter Plot |
| --- | --- |
| Connects data points | Displays individual points |
| Shows trends | Shows relationships |
| Uses plt.plot() | Uses plt.scatter() |

## Libraries Used

- NumPy
- Matplotlib

## Learning Outcomes

After completing this lesson, learners should be able to
create line plots and scatter plots, visualize mathematical
functions, customize graphs, and interpret relationships
between numerical variables.
