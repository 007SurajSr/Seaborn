import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

y_1 = sns.load_dataset("penguins").head(50)

# x_1 = pd.DataFrame({"var": var, "var_1": var_1})

# sns.lineplot(x = "var", y = "var_1", data = x_1)
# print(y_1)

sns.lineplot(x="bill_length_mm", y="bill_depth_mm", data = y_1, hue= "sex", style = "sex", 
palette = 'Accent', markers =  [ "o" , ">"] , dashes = False, legend = "full" )
plt.grid()
plt.title("python")

plt.show()