#import all libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

#import dataset
df=pd.read_excel("D:\\Excel&CSV\\financial_loan.xlsx")

#exploring data
print (df)
print (df.head(3))
print(df.tail(2))

#size of Data
print("Size of data= ",df.shape)

#metadata of data
print("No's of rows= ",df.shape[0]) 


#metadata of data
print("No's of columns= ",df.shape[1]) 

#imformation of field
print(df.columns)

#datatype of field
print(df.dtypes)

#structure of data
print(df.info)


#structure of data
print(df.info())

#summary of data
print(df.describe())

#KPIS*****************
#Total loan application
total_loan_application=df["id"].count()
print("Total_loan_application : ",total_loan_application)

#MTD  Total loan application
latest_issue_date=df["issue_date"].max()
print(latest_issue_date)
latest_year=latest_issue_date.year
print(latest_year)
latest_month=latest_issue_date.month
print(latest_month)
mtd_data=df[(df["issue_date"].dt.year==latest_year)&(df["issue_date"].dt.month==latest_month)]
mtd_loan_applications=mtd_data["id"].count()
print(mtd_loan_applications)

#Total funded Amount

total_funded_amount=df['loan_amount'].sum()
total_funded_amount_million=total_funded_amount/1000000
print("total_funded_amount===  ",total_funded_amount_million)


#MTD Total funded Amount
latest_issue_date=df["issue_date"].max()
print(latest_issue_date)
latest_year=latest_issue_date.year
print(latest_year)
latest_month=latest_issue_date.month
print(latest_month)
mtd_data=df[(df["issue_date"].dt.year==latest_year)&(df["issue_date"].dt.month==latest_month)]
mtd_total_funded_amount=mtd_data['loan_amount'].sum()
mtd_total_funded_amount_million=mtd_total_funded_amount/1000000
print("MTD_total_funded_amount===  ",mtd_total_funded_amount_million)


#Total Amount Received

total_received_amount=df['total_payment'].sum()
total_received_amount_million=total_received_amount/1000000
print("Total  Received amount=  ",total_received_amount_million)


#MTD Total Received Amount
latest_issue_date=df["issue_date"].max()
print(latest_issue_date)
latest_year=latest_issue_date.year
print(latest_year)
latest_month=latest_issue_date.month
print(latest_month)
mtd_data=df[(df["issue_date"].dt.year==latest_year)&(df["issue_date"].dt.month==latest_month)]
total_received_amount=mtd_data['total_payment'].sum()
total_received_amount_million=total_received_amount/1000000
print("Total  Received amount=  ",total_received_amount_million)

#Average Interest Rate
average_interest_rate=df['int_rate'].mean()*100
print("Average Interest Rate=",average_interest_rate)

#Average Debt to income ratio(DTI)
average_DTI=df['dti'].mean()*100
print("Average Debt to income ratio(DTI) = ",average_DTI)


#GOOD LOAN METRICS****************
good_loan=df[df['loan_status'].isin(["Fully Paid","Current"])]
#print(good_loan)

total_loan_applications=df['id'].count()

good_loan_application=good_loan['id'].count()
print("good_loan_application= ",good_loan_application)

good_loan_funded_amount=good_loan['loan_amount'].sum()
print("good_loan_funded_amount =",good_loan_funded_amount)

good_loan_received_amount=good_loan['total_payment'].sum()
print("good_loan_received_amount =",good_loan_received_amount)

Good_loan_percentage=(good_loan_application/total_loan_applications)*100
print("Good Loan Application Percentage = ", Good_loan_percentage)

#BAD LOAN METRICS******************
bad_loan=df[df['loan_status'].isin(["Charged Off"])]
#print(bad_loan)

total_loan_applications=df['id'].count()

bad_loan_application=bad_loan['id'].count()
print("Bad_loan_application= ",good_loan_application)

bad_loan_funded_amount=bad_loan['loan_amount'].sum()
print("Bad_loan_funded_amount =",bad_loan_funded_amount)

bad_loan_received_amount=bad_loan['total_payment'].sum()
print("Bad_loan_received_amount =",bad_loan_received_amount)

Bad_loan_percentage=(bad_loan_application/total_loan_applications)*100
print("Bad Loan Application Percentage = ",Bad_loan_percentage)

#CHARTS***************

#Monthly Trends by issue Date for  Total funded amount
monthly_funded=(
    df.sort_values('issue_date')
    .assign(month_name=lambda x:x['issue_date'].dt.strftime('%b %y'))
    .groupby('month_name',sort=False)['loan_amount']
    .sum()
    .div(1_000_000)
    .reset_index(name='total_funded_amount')
)
plt.plot(monthly_funded['month_name'],monthly_funded['total_funded_amount'],linewidth=2,marker='*',color="red")
plt.fill_between(monthly_funded['month_name'],monthly_funded['total_funded_amount'],color="green")
plt.title("Monthly Trends by issue Date for funded amount")
plt.xlabel("month")
plt.ylabel("Funded Amount")
plt.grid(True,linestyle="-")
plt.show()

#Monthly Trends by issue Date for  Total received amount
monthly_received=(
    df.sort_values('issue_date')
    .assign(month_name=lambda x:x['issue_date'].dt.strftime('%b %y'))
    .groupby('month_name',sort=False)['loan_amount']
    .sum()
    .div(1_000_000)
    .reset_index(name='total_received_amount')
)
plt.plot(monthly_received['month_name'],monthly_received['total_received_amount'],linewidth=2,marker='*',color="black")
plt.fill_between(monthly_received['month_name'],monthly_received['total_received_amount'],color="blue")
plt.title("Monthly Trends by issue Date for received amount")
plt.xlabel("month")
plt.ylabel("Received Amount")
plt.grid(True,linestyle="-")
plt.show()



#Monthly Trends by issue Date for  Total loan applications
monthly_application=(
    df.sort_values('issue_date')
    .assign(month_name=lambda x:x['issue_date'].dt.strftime('%b %y'))
    .groupby('month_name',sort=False)['loan_amount']
    .sum()
    .div(1_000_000)
    .reset_index(name='total_loan_application')
)
plt.plot(monthly_application['month_name'],monthly_application['total_loan_application'],linewidth=2,marker='^',color="Cyan")
plt.fill_between(monthly_application['month_name'],monthly_application['total_loan_application'],color="black")
plt.title("Monthly Trends by issue Date for received amount")
plt.xlabel("month")
plt.ylabel("Number of Applications")
plt.grid(True,linestyle=":")
plt.show()


#Regional Analysis by State for Total Funded Amount
State_funding=df.groupby('address_state')['loan_amount'].sum().sort_values(ascending=True)
plt.barh(State_funding.index,State_funding.values,color='lightcoral')
plt.title("Total Funded Amount by State")
plt.xlabel("Funded Amount")
plt.ylabel("State")
plt.tight_layout()
plt.show()


#Loan Term Analysis
term_funding=df.groupby('term')['loan_amount'].sum()
plt.pie(term_funding,labels=term_funding.index,
        startangle=90,
        autopct='%.1f%%',
        colors=["#65c724", "#b1215f" ])
plt.title("Total funded amount by term")
# this is for donut chart
plt.gca().add_artist(plt.Circle((0,0),0.70,color='white'))
plt.show()

#Employee length analysis
emp_funding=df.groupby('emp_length')['loan_amount'].sum().sort_values(ascending=True)
plt.barh(emp_funding.index,emp_funding.values,color='purple')
plt.title("Total Funded Amount by Employee Length")
plt.xlabel("Loan Amount")
plt.ylabel("Employee length")
plt.tight_layout()
plt.show()


#Loan Purpose by Total Funded Amount
purpose_funding=df.groupby('purpose')['loan_amount'].sum().sort_values(ascending=True)
plt.barh(purpose_funding.index,purpose_funding.values,color='skyblue')
plt.title("Total Funded Amount by Loan Purpose")
plt.xlabel("Loan Amount")
plt.ylabel("Loan Purpose")
plt.tight_layout()
plt.show()


#Home Ownership by Total Funded Amount
home_ownership=df.groupby('home_ownership')['loan_amount'].sum().sort_values(ascending=True)
plt.pie(term_funding,labels=term_funding.index,
        startangle=90,
        autopct='%.1f%%',
        colors=["#7003ca", "#efb574" ])
plt.title("Total funded amount by home ownership")
plt.show()