# Model Persistence — Pickle and Joblib

## 1. Introduction

Model persistence is the process of saving a trained machine learning model and loading it later without retraining.

Training machine learning models can require significant time and computational resources. Saving trained models allows them to be reused efficiently.

## 2. Libraries

- **Pandas:** Data manipulation and analysis.
- **NumPy:** Numerical and array operations.
- **Matplotlib:** Data visualization.
- **Scikit-learn:** Machine learning model creation and training.
- **Pickle:** Saving and loading Python objects.
- **Joblib:** Efficient storage of Python objects, especially those containing large NumPy arrays.

## 3. Dataset

| Area | Price |
|---:|---:|
| 2600 | 550000 |
| 3000 | 565000 |
| 3200 | 610000 |
| 3600 | 680000 |
| 4000 | 725000 |

The dataset contains house areas and their corresponding prices.

## 4. Model Creation and Training

```python
x = df[["area"]].values
y = df["price"].values

model = linear_model.LinearRegression()
model.fit(x, y)
```

The Linear Regression model learns the relationship between house areas and prices.

## 5. Testing the Trained Model

```python
print(model.predict([[2600]]))
```

Output:

```text
[533664.38356164]
```

The trained model predicts the price of a house with an area of 2600.

## 6. Pickle

Pickle is a built-in Python module used to serialize and deserialize Python objects.

- **Serialization:** Converting an object into a format that can be stored.
- **Deserialization:** Reconstructing an object from its stored representation.

### Importing Pickle

```python
import pickle
```

### Saving the Model

```python
with open("model_pickle.pkl", "wb") as f:
    pickle.dump(model, f)
```

- open(): Opens or creates the file.
- wb: Write Binary mode.
- f: Represents the opened file.
- pickle.dump(): Saves the trained model.
- with: Automatically closes the file after the operation.

### Loading the Model

```python
with open("model_pickle.pkl", "rb") as f:
    m2 = pickle.load(f)
```

- rb: Read Binary mode.
- pickle.load(): Reconstructs the saved model.
- m2: Stores the loaded model.

### Making Predictions

```python
print(m2.predict([[5000]]))
```

Output:

```text
[859554.79452055]
```

The loaded model can generate predictions without being trained again.

## 7. Joblib

Joblib is a Python library commonly used to save and load machine learning models. It is particularly efficient for objects containing large NumPy arrays.

### Importing Joblib

```python
import joblib
```

### Saving the Model — Method 1

```python
with open("model_pickle.joblib", "wb") as f:
    joblib.dump(model, f)
```

This method uses a file object, similar to Pickle.

### Saving the Model — Method 2

```python
joblib.dump(model, "model_joblib.joblib")
```

This method accepts a filename directly and does not require manually opening the file.

### Loading the Model

```python
m3 = joblib.load("model_joblib.joblib")
```

The saved model is loaded into the m3 variable.

### Making Predictions

```python
print(m3.predict([[5000]]))
```

Output:

```text
[859554.79452055]
```

Both Pickle and Joblib produce the same prediction because they store the same trained model.

## 8. Checking the Intercept

```python
print("Intercept:", m3.intercept_)
```

Output:

```text
Intercept: 180616.43835616432
```

The loaded model preserves its learned parameters, including its coefficients and intercept.

## 9. Pickle vs. Joblib

| Feature | Pickle | Joblib |
|---|---|---|
| Saving | pickle.dump() | joblib.dump() |
| Loading | pickle.load() | joblib.load() |
| Built-in Python module | Yes | No |
| Direct filename support in dump() | No | Yes |
| Optimized for large NumPy arrays | No | Yes |
| Requires retraining after loading | No | No |
| Common file extension | .pkl | .joblib |

## 10. Advantages of Model Persistence

- Avoids unnecessary model retraining.
- Saves computational resources and time.
- Allows trained models to be reused.
- Preserves learned model parameters.
- Supports machine learning application development and deployment.

## 11. Security and Compatibility

- Never load Pickle or Joblib files from untrusted sources.
- Loading malicious serialized files can execute arbitrary Python code.
- Saved models may not be compatible with different library versions.
- Keep track of the Python and Scikit-learn versions used during training.

## 12. Key Takeaways

- fit(): Trains a machine learning model.
- predict(): Generates predictions.
- pickle.dump(): Saves a Python object.
- pickle.load(): Loads a saved Python object.
- joblib.dump(): Saves a model efficiently.
- joblib.load(): Loads a saved model.
- wb: Write Binary mode.
- rb: Read Binary mode.
- Model persistence allows trained models to be reused without retraining.