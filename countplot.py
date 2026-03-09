import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

y = sns.load_dataset("tips")

# print(y)

sns.countplot(x="sex", data = y)
plt.show()

sns.barplot(x="sex", y="size", data = y, hue = "smoker",  color = "r", saturation = 0.25)
#  palette = "bwr",
plt.show()