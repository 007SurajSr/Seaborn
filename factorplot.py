#factorplot is updated to catplot

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

var = sns.load_dataset('tips')

sns.catplot(x='size', y = 'tip', data = var, kind = 'box', hue = 'sex' ) # point, box, bar
plt.show()

sns.catplot(x='size', y = 'tip', data = var, kind = 'bar', hue = 'sex' ) # point, box, bar
plt.show()

sns.catplot(x='size', y = 'tip', data = var, kind = 'point', hue = 'sex' ) # point, box, bar
plt.show()
