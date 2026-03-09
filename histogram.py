import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

var = sns.load_dataset("penguins")

sns.displot(var["flipper_length_mm"], bins = [170,180,190,200,210,220,230,240], kde=True, rug = True, color ="g"  )
sns.displot(var["flipper_length_mm"],  kde=True, rug = True, color ="g", log_scale = True  )


plt.show()


4
