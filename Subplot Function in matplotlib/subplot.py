import matplotlib.pyplot as plt

#fig, ax = plt.subplots(nrow, ncolumn, figsize=(width, height))
fig, ax = plt.subplots(1, 2, figsize=(10, 5))
x =[1, 2, 3, 4]
y = [10, 20, 25, 30]

ax[0].plot(x, y, marker='o', color='green')

ax[0].set_title('Line Chart')

ax[1].bar(x, y)
ax[1].set_title('Bar Chart')

fig.suptitle('comperision: Line and Bar Charts', fontsize=16)

plt.tight_layout()
plt.show()

