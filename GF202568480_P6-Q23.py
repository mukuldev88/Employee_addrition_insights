import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
rows = [
    ("E1", "Dev", 1, 6.5, "Yes", "Yes"),
    ("E2", "Dev", 4, 12, "No", "No"),
    ("E3", "QA", 2, 5, "Yes", "Yes"),
    ("E4", "HR", 6, 9, "No", "No"),
    ("E5", "Dev", 3, 10, "Yes", "Yes"),
    ("E6", "QA", 7, 11, "No", "No"),
    ("E7", "Sales", 1, 4.5, "Yes", "Yes"),
    ("E8", "Sales", 5, 8, "No", "No"),
    ("E9", "Dev", 8, 22, "No", "No"),
    ("E10", "HR", 2, 5.5, "Yes", "No"),
    ("E11", "QA", 4, 8.5, "Yes", "Yes"),
    ("E12", "Sales", 3, 7, "No", "Yes"),
]
df = pd.DataFrame(rows, columns=["id", "dept", "years", "salary_lpa", "overtime", "left"])
df["left"] = df["left"].map({"Yes": 1, "No": 0})
print(df)
overall_rate = df["left"].mean() * 100
print("Overall attrition rate:", round(overall_rate, 2), "%")
dept_rate = df.groupby("dept")["left"].mean() * 100
print(dept_rate.round(2))
print("Highest attrition department:", dept_rate.idxmax())
overtime_ct = pd.crosstab(df["overtime"], df["left"], normalize="index")
print(overtime_ct.round(2))
df["exp_band"] = pd.cut(df["years"], bins=[-1, 2, 5, 100], labels=["0-2", "3-5", "6+"])
band_rate = df.groupby("exp_band", observed=True)["left"].mean() * 100
print(band_rate.round(2))
print("Highest attrition band:", band_rate.idxmax())
avg_salary = df.groupby("left")["salary_lpa"].mean()
leavers = avg_salary[1]
stayers = avg_salary[0]
print("Average salary of leavers:", round(leavers, 2), "LPA")
print("Average salary of stayers:", round(stayers, 2), "LPA")
print("Difference (stayers - leavers):", round(stayers - leavers, 2), "LPA")
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="dept", hue="left")
plt.title("Department vs Attrition")
plt.savefig("countplot.png", dpi=150, bbox_inches="tight")
plt.show()
plt.figure(figsize=(6, 4))
sns.boxplot(data=df, x="left", y="salary_lpa")
plt.title("Salary by Attrition")
plt.savefig("boxplot.png", dpi=150, bbox_inches="tight")
plt.show()
