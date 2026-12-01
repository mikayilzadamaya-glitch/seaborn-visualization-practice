"""
Seaborn practice: categorical, matrix and regression plots.

Uses the built-in seaborn datasets ('tips' and 'flights'),
so no external data files are needed.
"""
import matplotlib.pyplot as plt
import seaborn as sns

tips = sns.load_dataset("tips")
print(tips.head())

# --------------------------------------------------
# Categorical plots
# --------------------------------------------------
plt.figure()
sns.stripplot(x="day", y="total_bill", hue="sex", data=tips)
plt.title("Total bill by day (stripplot)")
plt.show()

plt.figure()
sns.swarmplot(x="day", y="total_bill", hue="sex", data=tips)
plt.title("Total bill by day (swarmplot)")
plt.show()

# --------------------------------------------------
# Matrix plots
# --------------------------------------------------
flights = sns.load_dataset("flights")
print(flights.head())

corr = tips.corr(numeric_only=True)
print(corr)
# Correlation ranges from -1 to 1:
#   0  -> no linear relationship
#   1  -> perfect positive relationship
#  -1  -> perfect negative relationship
# Values above ~0.5 (in absolute terms) indicate a noticeable dependency.

plt.figure()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation matrix (tips)")
plt.show()

pv_flights = flights.pivot_table(index="month", columns="year", values="passengers")
print(pv_flights.head())

plt.figure(figsize=(10, 6))
sns.heatmap(pv_flights, cmap="magma")
plt.title("Monthly passengers by year (flights)")
plt.show()

# --------------------------------------------------
# Regression plots
# --------------------------------------------------
# Linear model: y = kx + b  (e.g. y = 2x + 1)
sns.lmplot(x="total_bill", y="tip", data=tips)
plt.show()

sns.lmplot(x="total_bill", y="tip", data=tips, hue="sex",
           markers=["o", "v"], palette="coolwarm")
plt.show()

sns.lmplot(x="total_bill", y="tip", data=tips, row="sex", col="time")
plt.show()
