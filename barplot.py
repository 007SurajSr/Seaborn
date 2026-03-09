import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

var = sns.load_dataset("penguins")

# sns.barplot(x=var.island, y=var.bill_length_mm)

order_1 = ["Dream", "Torgersen", "Biscoe"]

# sns.barplot(x="island", y="bill_length_mm", data = var, hue = "sex", 
# order = order_1 ,  hue_order = ["Female", "Male"], orient = "v", palette = "icefire")

sns.set(style="darkgrid")
sns.barplot(x="island", y="bill_length_mm", data=var, hue="sex", order= order_1,
hue_order = ["Female", "Male"], orient = "v", saturation = 100, errcolor = "b")

# sns.barplot(x="bill_depth_mm", y="bill_length_mm", data = var, orient = "h")

# sns.barplot(x="island", y = "bill_length_mm", data = var, color = "g")

plt.show()

