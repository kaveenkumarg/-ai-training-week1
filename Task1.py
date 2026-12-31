import  pandas as pd
import numpy as np
import matplotlib.pyplot as plt
employee_data={
    "id":[1,2,3,4,5,6,7,8],
    "name":["Arun","Priya","Rahul","Divya","Karthik","Meena","Suresh","Anitha"],
    "department":["Sales","HR","IT","IT","Finance","Sales","IT","HR"],
    "salary":[3000,45000,60000,75000,90000,52000,68000,48000],
    "city":["Chennai","Chennai","Bangalore","Chennai","Mumbai","Bangalore","Chennai","Mumbai"]
}
ed=pd.DataFrame(employee_data)
ed.to_csv("employees.csv",index=False)

employees=pd.read_csv("employees.csv")
print(employees)

#Bar Chart

avg_salary=employees.groupby("department")["salary"].mean()
print("Average Salary per Department:")
print(avg_salary)
plt.bar(avg_salary.index,avg_salary.values)
plt.title("Average salary per deparment")
plt.xlabel("Deparment")
plt.ylabel("Average salary")

for index ,value in  enumerate(avg_salary.values):
    plt .text(index,value,f"{value:.2f}",ha="center",va="bottom")
plt.savefig("average_salary.png")
plt.show()

# Histogram 

salary=employees["salary"]
plt.hist(salary,bins=5)
plt.title(" Salary Histogram ")
plt.xlabel("salary")
plt.ylabel("Number of employees")

plt.savefig("salary_Histogram.png")
plt.show()

#Scatter plot

departments=employees["department"].unique()
for departmemt in departments:
    departmemt_data=employees[employees["department"]==departmemt]
    plt.scatter(
        departmemt_data["id"],
        departmemt_data["salary"],
        label=departmemt
    )

plt.xlabel("Emply _id")
plt.ylabel("Salary")
plt.legend(title="Department")
plt.grid()
plt.savefig("employee_scatter.png")
plt.show()


#line Chart


months=["jan","feb","mar","apr","may","jun"]
sales=[12,15,14,18,22,25]
plt.figure()
plt.plot(months,sales,marker="o",label="Monthly sales")
plt.title("Monthly sales (January to june)")
plt.xlabel("Month")
plt.ylabel("sales")

plt.legend()

plt.savefig("monthly_sales.png")
plt.show()