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