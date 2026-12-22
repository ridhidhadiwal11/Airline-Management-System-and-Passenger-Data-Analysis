from sklearn.metrics import confusion_matrix
import pandas as pd

# Example data (replace this with actual true labels and predicted values)
true_labels = ['On Time', 'Delayed', 'On Time', 'Delayed', 'On Time']  # Actual flight statuses
predicted_labels = ['On Time', 'On Time', 'On Time', 'Delayed', 'Delayed']  # Predicted flight statuses

# Generate confusion matrix
conf_matrix = confusion_matrix(true_labels, predicted_labels, labels=["On Time", "Delayed"])

# Convert confusion matrix to DataFrame for better readability
conf_matrix_df = pd.DataFrame(conf_matrix, index=["Actual On Time", "Actual Delayed"], columns=["Predicted On Time", "Predicted Delayed"])

# Print the confusion matrix
print(conf_matrix_df)
