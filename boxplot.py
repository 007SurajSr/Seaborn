import seaborn as sns
import matplotlib.pyplot as plt

var = sns.load_dataset("tips")

sns.set(style="whitegrid")
# sns.boxplot(x='day', y= "total_bill", data = var, hue = 'time')
# plt.show()

# sns.boxplot(x='day', y= "total_bill", data = var, hue = 'sex', color = 'g', order =['Fri', 'Sun', 'Thur', 'Sat'],
# showmeans = True, meanprops ={'marker':'+', 'markeredgecolor': 'b'}, linewidth =3, palette = 'plasma', orient='v') 
# plt.show()

# sns.boxplot( data = var,showmeans = True, meanprops ={'marker':'+', 'markeredgecolor': 'b'}, linewidth =3,
#  palette = 'plasma', orient='h',) 
# plt.show()

# sns.boxplot( data = var,showmeans = True, meanprops ={'marker':'+', 'markeredgecolor': 'b'}, linewidth =3,
# palette = 'plasma', orient='h',) 
# plt.show()

sns.boxplot( x=var['total_bill'] ) 
plt.show()