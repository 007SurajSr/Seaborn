import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import seaborn as sns


var = np.linspace(1,10,20).reshape(4,5)
#print(x)


y = {"fontsize":20, "color":"r"}
v = sns.heatmap(var, vmin = 0, vmax = 10, cmap = 'PuOr', annot = True, annot_kws = y, linewidth = 10, linecolor = "y",
cbar = False, xticklabels = False, yticklabels = False)
v.set(xlabel = "python", ylabel = "wscube")
sns.set(font_scale = 1 )
plt.show()


# var = sns.load_dataset("anagrams")
# x = var.drop(columns=["attnr"], axis = 1)


# sns.heatmap(x, vmin = 0, vmax = 10, cmap = 'PuOr', annot = True)
# plt.show()



# data = np.array([
#                 [1, 2, 3, 4, 5],
#                 [6, 7, 8, 9, 10]
#                 ])

# labels = np.array([
#                 ["a0","a1","a2","a3","a4"],
#                 ["b0","b1","b2","b3","b4"]
# ])

# y= {"fontsize":20, "color":"r"}        
# sns.heatmap(data, vmin = 0, vmax = 10, cmap = 'PuOr', annot = labels , fmt = 's',  )

#plt.show()