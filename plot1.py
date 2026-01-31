import matplotlib.pyplot as plt

x = ["mon", "tue", "wed", "thu", "fri"] # x-axis labels
y = [10, 15, 13, 17, 20]     # y-axis values
plt.plot(x, y)              # create line plot

plt.title('Bakery sales this Week!')
plt.xlabel('Day of the week')
plt.ylabel('Sales per day')
plt.show()
