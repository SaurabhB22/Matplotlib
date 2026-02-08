import matplotlib.pyplot as plt

# plt.plot(x,y,color="color_name",linestyle="line_style",linewidth=value,marker="marker_symbol",label="label_name")
months=[1,2,3,4]
sales=[1000,1500,800,2000]
plt.plot(months,sales,color="blue",linestyle="--",linewidth=3,marker="o",label="2025 sales data")
plt.show()

