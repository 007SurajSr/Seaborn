import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

y1 = sns.load_dataset("tips")

# sns.violinplot(x= "day", y = "total_bill", data = y, hue = "time" )
# plt.show()

# sns.violinplot(x= "day", y = "total_bill", data = y, linewidth = 2, palette = "Dark2", )
# # saturation = 0.25, color = "y"
# plt.show()

# sns.violinplot(x= "time", y = "total_bill", data = y , order = ["Dinner", "Lunch"], inner = "points" )
# plt.show()

# sns.violinplot(x= "day", y = "total_bill",  data = y , hue = "sex", split = True , scale = "count" )
# plt.show()

sns.violinplot(y= y1["total_bill"]  )
plt.show()