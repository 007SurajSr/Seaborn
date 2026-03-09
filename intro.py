import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

var = [1,4,2,5,63]
var_1 = [74,58,96,21,45]



x_1 = pd.DataFrame({"var":var, "var_11":var_1})

sns.lineplot(x="var", y = "var_11", data=x_1)

plt.show()

