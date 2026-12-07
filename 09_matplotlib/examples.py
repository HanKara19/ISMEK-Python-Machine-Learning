
import numpy as np
import matplotlib.pyplot as plt


# 1. Basic Line Plot

x = [0, 1, 2, 3, 4, 5, 6]
y = [0, 2, 4, 6, 8, 10, 12]

plt.figure(figsize=(6, 4))
plt.plot(x, y)
plt.title("y = 2x")
plt.show()


# 2. Negative Linear Function

x = np.arange(7)
y = -3 * x

plt.figure(figsize=(6, 4))
plt.plot(x, y, linestyle="--", color="black")
plt.title("y = -3x")
plt.show()


# 3. Linear Function with NumPy

x = np.arange(6)
y = 4 * x - 2

plt.figure(figsize=(6, 4))
plt.plot(x, y, "--", color="black")
plt.title("y = 4x - 2")
plt.show()


# 4. Line Plot with Labels and Grid

x = np.arange(10)
y = 2 * x + 3

plt.figure(figsize=(6, 4))
plt.plot(x, y, color="blue", label="y = 2x + 3")

plt.title("Linear Function")
plt.xlabel("x")
plt.ylabel("y")

plt.grid(True)
plt.legend()
plt.show()


# 5. Nonlinear Function - Sine

x = np.arange(100) / 10
y = np.sin(x)

plt.figure(figsize=(6, 4))
plt.plot(x, y)
plt.title("Sine Function")
plt.show()


# 6. Multiple Lines

x = np.arange(6)

y1 = x * 2
y2 = x ** 2

plt.figure(figsize=(6, 4))

plt.plot(x, y1, label="2x")
plt.plot(x, y2, label="x squared")

plt.title("Multiple Lines")
plt.legend(loc="upper left")
plt.show()


# 7. Scatter Plot and Line Plot

x = np.arange(7)
y = 2 * x

plt.figure(figsize=(6, 4))

plt.scatter(x, y, color="red")
plt.plot(x, y, color="blue")

plt.title("Line and Scatter Plot")
plt.show()


# 8. Sine and Cosine Functions

x = np.arange(100) / 10

plt.figure(figsize=(6, 4))

plt.scatter(
    x,
    np.cos(x),
    color="red",
    label="Cosine"
)

plt.plot(
    x,
    np.sin(x),
    color="green",
    linestyle="--",
    label="Sine"
)

plt.title("Sine and Cosine")
plt.legend(loc="upper right")
plt.show()


# 9. Line Plot Customization

x = np.arange(7)
y = 2 * x

plt.figure(figsize=(6, 4))

plt.plot(
    x,
    y,
    color="blue",
    marker="s",
    markersize=10,
    alpha=0.5
)

plt.title("Customized Line Plot")
plt.show()


# 10. Scatter Plot Customization

x = np.arange(100) / 10
y = np.cos(x)

plt.figure(figsize=(6, 4))

plt.scatter(
    x,
    y,
    color="red",
    label="Cosine",
    s=40,
    edgecolors="blue",
    linewidths=2,
    alpha=0.5
)

plt.title("Customized Scatter Plot")
plt.legend()
plt.show()
