import matplotlib.pyplot as plt
months=[1,2,3,4]
sales=[1000,1500,800,2000]
plt.plot(months,sales,color="blue",linestyle="-",linewidth=3,marker="o",label="2025 sales data")
plt.xlabel("Months")
plt.ylabel("Sales per Month")
plt.title("Sales of Bakery in a Week")
plt.legend(loc="upper left",fontsize=10)
plt.grid(color="grey",linestyle="--",linewidth=1)
plt.xticks([1,2,3,4],['M1','M2','M3','M4'])
plt.show()