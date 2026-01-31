'''
Docstring for Histogram_plot
plt.hist(data, bins=value, color='color name or hex code', edgecolor='color name or hex code', label='label name')
'''

import matplotlib.pyplot as plt

scores = [55, 67, 45, 70, 89, 90, 78, 65, 88, 92, 73, 84, 77, 69, 95, 81, 60, 72, 85, 91]
plt.hist(scores, bins=5, color='purple', edgecolor='black', label='Student Scores Distribution')
plt.xlabel('Score Ranges')
plt.ylabel('Number of Students')
plt.title('Histogram of Student Scores')
plt.legend(loc='upper right', fontsize=10)
plt.show()