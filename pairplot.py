import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

y = sns.load_dataset("tips")

# sns.pairplot(y, hue = "sex")
# plt.show()

# sns.pairplot(y, vars=["total_bill", "tip"], hue = "sex")
# plt.show()

# sns.pairplot(y, vars=["total_bill", "tip"], hue = "sex", hue_order=["Female", "Male"], palette = "BuGn")
# plt.show()

# sns.pairplot(y, hue = "sex", hue_order=["Female", "Male"], kind = 'kde', diag_kind = 'hist', markers = ["*","<"]) #'scatter', 'kde', 'hist', 'reg'
# plt.show()

sns.pairplot(y, hue = "sex", hue_order=["Female", "Male"], markers = ["*","<"]) #'scatter', 'kde', 'hist', 'reg'
plt.show()