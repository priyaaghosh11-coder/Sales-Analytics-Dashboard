import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


#CREATE DATABASE
np.random.seed(42)

students = pd.DataFrame({
    "Student_ID": [f"STU{i:03}" for i in range(1, 101)],
    "Student_Name": [f"Student_{i}" for i in range(1, 101)],
    "Department": np.random.choice(
        ["ECE", "CSE", "IT", "EE"], 100
    ),
    "Year": np.random.choice([1, 2, 3], 100)
})

dates = pd.date_range("2026-07-01", periods=30)

attendance = pd.MultiIndex.from_product(
    [students["Student_ID"], dates],
    names=["Student_ID", "Date"]
).to_frame(index=False)

attendance["Status"] = np.random.choice(
    ["Present", "Absent"],
    size=len(attendance),
    p=[0.85, 0.15]
)

attendance = attendance.merge(
    students, on="Student_ID"
)

attendance = attendance[
    ["Student_ID", "Student_Name", "Department",
     "Year", "Date", "Status"]
]

attendance.to_csv("attendance.csv", index=False)

print(attendance.head())
print("Dataset created successfully!")


#DATA LOADING AND INSPECTION

df=pd.read_csv('attendance.csv')

#first 5 records
print(df.head())

#dataset dimension
print('Shape:',df.shape)

#column information
print(df.info())

#statistical summary
print(df.describe(include='all'))

#missing values
print(df.isnull().sum())

#duplicate records
print(df.duplicated().sum())

print(df['Status'].value_counts())

#convert date to datetime format
df['Date']=pd.to_datetime(df['Date'])

df=df.drop_duplicates()

#trim extra space from text column
df['Student_Name']=df['Student_Name'].str.strip()
df['Department']=df['Department'].str.strip()
df['Status']=df['Status'].str.strip()


#standarized attendance status
df['Status']=df['Status'].str.title()

print(df.dtypes)
print(df.head())

print('Cleaning Complete!')


#EDA

#total records
print('total records:',len(df))

#attendance distribution
print(df['Status'].value_counts())

#attendance percentage
print(df['Status'].value_counts(normalize=True)*100)

#department wise student count
print(df.groupby('Department')['Student_ID'].nunique())

#year wise count
print(df.groupby('Year')['Student_ID'].nunique())

#unique students
print('total students:',df['Student_ID'].nunique())

print('Department:',df['Department'].nunique())


#STUDENT WISE ATTENDANCE ANALYSIS

student_attendance=df.groupby(['Student_ID','Student_Name','Department','Year']).agg(
    Total_Classes=('Status','count'),
    Classes_Attended=('Status',lambda x:(x=='Present').sum()),
    Classes_Missed=('Status',lambda x: (x=='Absent').sum())
)

student_attendance['Attendance_Percentage']=(student_attendance['Classes_Attended']/student_attendance['Total_Classes'])*100

print(student_attendance.head())


#LOW ATTENDANCE ANALYSIS

low_attendance=student_attendance[student_attendance['Attendance_Percentage']<75]

print('Students below 75% attendance:')
print(low_attendance)

print('Total students with low attendance:')
print(len(low_attendance))

print('Average attendance percentage :',
student_attendance['Attendance_Percentage'].mean())


#DEPARTMENT WISE ANALYSIS

department_analysis=df.groupby('Department').agg(
    Total_Records=('Status','count'),
    present=('Status',lambda x:(x=='Present').sum()),
    absent=('Status',lambda x:(x=='Absent').sum())
)

department_analysis['Attendance_Percentage']=(department_analysis['present']/department_analysis['Total_Records'])*100

print(department_analysis)

print('Highest percentage department:', department_analysis['Attendance_Percentage'].idxmax())

print('Lowest percentage department:', department_analysis['Attendance_Percentage'].idxmin())


#MONTHLY ATTENDANCE ANALYSIS

df['Month']=df['Date'].dt.month_name()

monthly_analysis=df.groupby('Month').agg(
    Total_Classes=('Status','count'),
    present=('Status',lambda x:(x=='Present').sum()),
    absent=('Status',lambda x:(x=='Absent').sum())
)

monthly_analysis['Attendance_Percentage']=(monthly_analysis['present']/monthly_analysis['Total_Classes']*100)
print(monthly_analysis)


#DATA VISUALIZATION

attendance_counts=df['Status'].value_counts()

plt.figure(figsize=(7,7))

plt.pie(attendance_counts,labels=attendance_counts.index,autopct='%1.1f%%',startangle=90)

plt.title('Student attendance distribution')
plt.show()

plt.figure(figsize=(8,5))

plt.bar(department_analysis.index,department_analysis['Attendance_Percentage'])

plt.title('department wise attendance percentage')
plt.xlabel('department')
plt.ylabel('percentage %')

plt.ylim(0,100)
plt.show()


#Top 10 students

top_students=student_attendance.sort_values(
    by='Attendance_Percentage',ascending=False
).head(10).reset_index()

print("TOP 10 STUDENTS")
print(top_students)

bottom_students=student_attendance.sort_values(
    by='Attendance_Percentage',ascending=True
).head(10)

print("BOTTOM 10 STUDENTS")
print(bottom_students)


plt.figure(figsize=(10,5))

plt.bar(top_students['Student_Name'],top_students['Attendance_Percentage'])

plt.title('TOP 10 students by attendance-percentage')
plt.xlabel('student name')
plt.ylabel('percentage %')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


total_students=df['Student_ID'].nunique()
total_classes=len(df)
total_present=(df['Status']=='Present').sum()
total_absent=(df['Status']=='Absent').sum()
overall_attendance=(total_present/total_classes)*100
low_attendance_count=len(low_attendance)

print("\n========= STUDENT ATTENDANCE REPORT=========")

print('total students:',total_students)
print('atendance records:',total_classes)
print('students present:',total_present)
print('students absent:',total_absent)
print('overall attendance percentage :',round(overall_attendance,2),'%')
print('student below 75% attendance:',low_attendance_count)

print('==========================================================================')


#EXPORT RESULTS

student_attendance.to_csv('student_attendance_report.csv')

department_analysis.to_csv('department_attendance_report.csv')

low_attendance.to_csv('low_attendance_students.csv')

print("All reports exported successfully!")