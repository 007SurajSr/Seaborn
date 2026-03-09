import matplotlib.pyplot as plt
import seaborn as sns

var = sns.load_dataset('tips')

# sns.boxplot(y = var['total_bill'])
# plt.show()

# sns.barplot(x= 'day', y = 'total_bill', data = var, )
# plt.grid()
# plt.show()

# sns.set_style('darkgrid')
# sns.barplot(x= 'day', y = 'total_bill', data = var, )
# plt.show()



# sns.set_style('whitegrid')
# sns.barplot(x= 'day', y = 'total_bill', data = var )
# sns.despine()
# plt.show()


# sns.set_style('white')
# plt.figure(figsize = (12,5))
# sns.barplot(x= 'day', y = 'total_bill', data = var )
# sns.despine()
# plt.show()

sns.set_style('white')
#sns.set_context('popapster', font_scale=2)
#sns.set_context('paper', font_scale=2)
sns.set_context('talk', font_scale=2)
sns.barplot(x= 'day', y = 'total_bill', data = var, palette = 'cool' )
plt.show()