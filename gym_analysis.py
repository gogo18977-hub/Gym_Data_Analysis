import pandas as pd 
import numpy as np 
from matplotlib import pyplot as plt 
import seaborn as sns

df = pd.read_csv("C:/Users\gogo1/Downloads/gym_dataset_v2.csv")
#check for mising value
age_check = df.loc[(df['Age']<10) | (df['Age'] > 80)]
bmi_check = df.loc[(df['BMI']<18) | (df['BMI']>35)]
attendace_check = df.loc[(df['AttendancePerMonth']<0) & (df['AttendancePerMonth']< 30 ) ]

#descriptive analysis 
age_mean = df['Age'].mean()
bmi_mean = df['BMI'].mean()
attendace_mean = df['AttendancePerMonth'].mean()
plantype_mean= df.groupby("PlanType")['MonthlyFee'].mean()
number_plantype = df.groupby('PlanType').value_counts()
#business insight 
plantype_effect = df.groupby('PlanType')['AttendancePerMonth'].mean() # standard type is the most
city_effect = df.groupby('City')['AttendancePerMonth'].mean() # cairo and giza are the most
fitness_goal = df.groupby('FitnessGoal')['AttendancePerMonth'].mean() #Endurance is the most 
print(df)
#customer Segmentation 
High_Engagement = df.loc[df['AttendancePerMonth'] > 12 ]
Medium = df.loc[(df['AttendancePerMonth']>6) & (df['AttendancePerMonth']<=12)]
Low =df.loc[df['AttendancePerMonth'] <6]
num_of_High_Engagement = High_Engagement.count()
num_of_Medium = Medium.count()
num_of_low = Low.count()
High_Engagement_bmi = High_Engagement['BMI'].mean()
medium_Engagement_bmi= Medium['BMI'].mean()
low_Engagement_bmi = Low['BMI'].mean()

#Revenue  
df['Revenue']= df['MonthlyFee'] * df['MembershipDurationMonths']
Revenue_city = df.groupby('City')['Revenue'].sum()
Revenue_plan = df.groupby('PlanType')['Revenue'].sum()
Revenue_per_person = df['Revenue'].mean()

print(df)
print(plantype_effect)
print(city_effect)
print(fitness_goal)

sns.scatterplot(data=df , x= 'MembershipDurationMonths' , y= 'AttendancePerMonth' )
#plt.show()
# the plot show that if the MembershipDurationMonths increase the AttendancePerMonth increase 
# soultion : makes offers in group of months 

sns.regplot(data=df , x = 'Age'  , y = 'AttendancePerMonth')
#plt.show()
# the plot that the ages when it greater than 20 the attendace increase 
#soultion : aim at bigger slice of age 

sns.boxenplot(data= df , x= 'City' , y= 'AttendancePerMonth')
#plt.show()
#we must put interst on alex has the lowest mass and tanta the most 
sns.barplot(data=df , x= 'City' , y= 'Revenue')
plt.show()
# the plot show that the most revenue = giza and the lowest is alex bec the low capcity in branch 
sns.barplot(data=df , x = 'PlanType' , y= 'Revenue')
plt.show()


