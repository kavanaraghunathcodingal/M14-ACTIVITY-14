import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Create a random dataset
np.random.seed(42)
data = pd.DataFrame({
    "Math": np.random.randint(50, 100, 50),
    "Science": np.random.randint(40, 100, 50),
    "English": np.random.randint(30, 90, 50),
    "History": np.random.randint(20, 80, 50)
})

# Compute correlation matrix
corr = data.corr()

# Advanced visualization: Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(corr, annot=True, cmap="coolwarm", linewidths=0.5)
plt.title("Correlation Heatmap of Subjects", fontsize=16)
plt.show()
