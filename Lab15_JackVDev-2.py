"""
    Lab15_JackVDev-2.py
    Jack Verdin
    I chose Option 2 for this project, so this program will produce two plots of cubic numbers.
    7/30/2026
"""
import matplotlib.pyplot as plt

first_five = [1, 2, 3, 4, 5]
first_five_cubes = [1, 8, 27, 64, 125]

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.scatter(first_five, first_five_cubes, s=100)

# Set chart title and label axes.
ax.set_title("First Five Cubes", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Cube of Value", fontsize=14)

# Set size of tick labels.
ax.tick_params(labelsize=14)

plt.savefig('cubes_5.png', bbox_inches='tight')

x_values = range(1, 5001)
y_values = []
for x in x_values:
    y_values.append(x**3)

plt.style.use('seaborn-v0_8')
fig, biggraph = plt.subplots()
biggraph.scatter(x_values, y_values, s=1)

# Set chart title and label axes.
biggraph.set_title("First 5000 Cubes", fontsize=24)
biggraph.set_xlabel("Value", fontsize=14)
biggraph.set_ylabel("Cube of Value", fontsize=14)

# Set size of tick labels.
biggraph.tick_params(labelsize=14)
biggraph.axis([0, 5500, 0, (5200**3)])

plt.savefig('cubes_5000.png', bbox_inches='tight')