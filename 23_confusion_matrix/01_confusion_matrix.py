from sklearn.metrics import confusion_matrix
from sklearn.metrics import ConfusionMatrixDisplay
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score
from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import f1_score
from sklearn.metrics import classification_report

# Actual values
y_true = [0, 1, 1, 0, 1, 0, 0, 1, 0, 1]

# Predicted values
y_pred = [0, 1, 0, 0, 1, 1, 0, 1, 0, 1]

# step3
# create the confusion matrix

cm = confusion_matrix(y_true, y_pred)

print("Confusion Matrix:", cm)

#step4
#visualize the confusion matrix

disp = ConfusionMatrixDisplay(cm)

disp.plot(cmap="Blues")

plt.title("Confusion Matrix")

#step5

# Calculate performance metrics
accuracy = accuracy_score(y_true, y_pred)
precision = precision_score(y_true, y_pred)
recall = recall_score(y_true, y_pred)
f1 = f1_score(y_true, y_pred)

# Print performance metrics
print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print("F1 Score:", f1)

#ste6
#generate classification report

report = classification_report(y_true, y_pred)

print("\nClassification_report:", report)

plt.show()