import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

var = sns.load_dataset("tips")
#print(var)

# sns.stripplot(x='day', y='total_bill', data = var, hue = 'sex',
# palette = 'rocket_r', linewidth= 1, edgecolor = 'r') #, jitter= 20,  to expand the spreading of graph
# plt.show()

# sns.stripplot(x='day', y='total_bill', data = var, hue = 'sex',
# palette = 'rocket_r', linewidth= 1, edgecolor = 'r', size = 10, ) # size = 10 - we can increase the size of dots.
# plt.show()


# sns.stripplot(x='day', y='total_bill', data = var, hue = 'sex',
# palette = 'rocket_r', linewidth= 1, edgecolor = 'r', size = 10,   alpha = 0.2 ) 
# plt.show()

# sns.stripplot(x='day', y='total_bill', data = var, hue = 'sex',
# palette = 'rocket_r', marker = '*',  alpha = 0.8 ) 
# plt.show()

sns.stripplot( y = var["total_bill"])
plt.show()