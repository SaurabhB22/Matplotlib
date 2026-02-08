# plt.savefig("image_name.extension",dpi=value,bbox_inches="type")

import matplotlib.pyplot as plt
import pandas as pd
data={
    "Name":['Ram','Shyam','Saurabh','Rudra'],
    "Age":[28,25,20,21],
    "Salary":[20000,30000,500000,100000],
    "Performance Score":[85,90,97,92]
}
df=pd.DataFrame(data)

plt.bar(df["Name"],df["Salary"],color='orange',label='Salary Comparison')
plt.xlabel("Name of Employee")
plt.ylabel("Salary")
plt.title("Salary Comparison of Employees of Company")
plt.legend()
plt.savefig("Bar_chart.png",dpi=300,bbox_inches="tight")
plt.show()