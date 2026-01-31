import matplotlib.pyplot as plt

plt.scatter([1, 2, 3], [50, 55, 65], color='blue', marker='^', label='Student A')

plt.scatter([1, 2, 3], [70, 75, 80], color='red', marker='o', label='Student B')
# Create scatter plot

plt.xlabel('Hours Studied')
plt.ylabel('Exam Scores')
plt.title('Hours Studied vs Exam Scores')
plt.legend(loc='upper left', fontsize=10)
plt.grid(True)
plt.show()