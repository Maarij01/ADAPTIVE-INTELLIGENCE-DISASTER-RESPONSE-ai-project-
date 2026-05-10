# =========================================================
# MACHINE LEARNING MODULE
# KNN + Naive Bayes for Victim Survival Prediction
# File: ml_models.py
# =========================================================

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB

from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

# =========================================================
# CREATE DATASET
# =========================================================

data = {

    "Injury": [
        "Critical", "Critical", "Moderate", "Low",
        "Moderate", "Critical", "Low", "Moderate",
        "Critical", "Low"
    ],

    "Delay": [
        "High", "Low", "Low", "Low",
        "High", "High", "Low", "High",
        "Low", "Low"
    ],

    "Hazard": [
        "Yes", "Yes", "No", "No",
        "Yes", "Yes", "No", "No",
        "Yes", "No"
    ],

    "Survival": [
        "No", "Yes", "Yes", "Yes",
        "No", "No", "Yes", "Yes",
        "Yes", "Yes"
    ]
}

df = pd.DataFrame(data)

# =========================================================
# ENCODE CATEGORICAL DATA
# =========================================================

encoder = LabelEncoder()

df["Injury"] = encoder.fit_transform(df["Injury"])
df["Delay"] = encoder.fit_transform(df["Delay"])
df["Hazard"] = encoder.fit_transform(df["Hazard"])
df["Survival"] = encoder.fit_transform(df["Survival"])

# =========================================================
# FEATURES & TARGET
# =========================================================

X = df[["Injury", "Delay", "Hazard"]]
y = df["Survival"]

# =========================================================
# TRAIN TEST SPLIT
# =========================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42
)

# =========================================================
# KNN MODEL
# =========================================================

knn = KNeighborsClassifier(n_neighbors=3)

knn.fit(X_train, y_train)

knn_predictions = knn.predict(X_test)

# =========================================================
# NAIVE BAYES MODEL
# =========================================================

nb = GaussianNB()

nb.fit(X_train, y_train)

nb_predictions = nb.predict(X_test)

# =========================================================
# RESULTS
# =========================================================

print("\n==============================")
print("KNN RESULTS")
print("==============================")

print("Accuracy:",
      accuracy_score(y_test, knn_predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, knn_predictions))

print("\nClassification Report:")
print(classification_report(y_test, knn_predictions))

# ---------------------------------------------------------

print("\n==============================")
print("NAIVE BAYES RESULTS")
print("==============================")

print("Accuracy:",
      accuracy_score(y_test, nb_predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, nb_predictions))

print("\nClassification Report:")
print(classification_report(y_test, nb_predictions))

# =========================================================
# SAMPLE PREDICTION
# =========================================================

# Example:
# Injury = Critical
# Delay = High
# Hazard = Yes

sample = [[0, 0, 1]]

knn_result = knn.predict(sample)
nb_result = nb.predict(sample)

print("\n==============================")
print("SAMPLE PREDICTION")
print("==============================")

print("KNN Prediction:", knn_result[0])
print("Naive Bayes Prediction:", nb_result[0])

if knn_result[0] == 1:
    print("KNN: Victim likely to survive")
else:
    print("KNN: Victim survival risk HIGH")

if nb_result[0] == 1:
    print("Naive Bayes: Victim likely to survive")
else:
    print("Naive Bayes: Victim survival risk HIGH")