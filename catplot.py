#using the catplot we can draw list of plots in a signle time.


import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

var = sns.load_dataset('tips').head(20)

sns.catplot(x='tip', y= 'size', data = var, hue = 'sex', palette = 'Oranges', height = 10) 
plt.show()

sns.catplot(x='tip', y= 'size', data = var, hue = 'sex', palette = 'Oranges', kind = 'bar') 
plt.show()

sns.catplot(x='tip', y= 'size', data = var, hue = 'sex', palette = 'Oranges', kind = 'boxen') 
plt.show()

sns.catplot(x='day', y= 'size', data = var, hue = 'sex', palette = 'Oranges', kind = 'point') 
plt.show()

sns.catplot(x='day', y= 'size', data = var, hue = 'sex', palette = 'Oranges', kind = 'boxen') 
plt.show()

sns.catplot(x='day', y= 'size', data = var, hue = 'sex', palette = 'Oranges', kind = 'box') 
plt.show()