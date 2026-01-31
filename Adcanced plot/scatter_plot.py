'''
Docstring for Adcanced plot.scatter_plot
scatter is a graph where each point represents the values of two different variables.
plt.scatter(x, y , color='color name or hex code', marker='marker style', label='label name')

'''
import matplotlib.pyplot as plt

hour_studies = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
exam_scores = [50, 55, 65, 70, 75, 80, 85, 90, 95, 100]
# Create scatter plot
plt.scatter(hour_studies, exam_scores, color='blue', marker='^', label='Student Data')
plt.xlabel('Hours Studied')
plt.ylabel('Exam Scores')
plt.title('Hours Studied vs Exam Scores')
plt.legend(loc='upper left', fontsize=10)
plt.grid(True)
plt.show()


# iska use hota h jab hme do variable k beech ka co-relationship find  karna hota h jaise ki upar hours studied and exam scores ka relationship dikhaya gya h.
