import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

var = sns.load_dataset("penguins").head(20)


m = {"Male":"*", "Female":"o"}

sns.scatterplot(x="bill_length_mm", y="bill_depth_mm", data = var, hue = "sex", style = "sex",
sizes = (100,60), palette = "gist_ncar", alpha = 1, markers = m)

plt.show()

