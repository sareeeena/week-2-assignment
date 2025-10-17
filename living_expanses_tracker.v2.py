
name=input("Enter your name: ")
montly_income=float(input("Enter your montly income (scholarship+part-time job): "))
fixed_expanses=float(input("Enter your variable expanses (Dorm/rent,meal plan,textbooks(monthly average): "))
variable_expanses=float(input("Enter your variable expanses (personal items,social activities,transportation): "))
current_balance=float(input("Enter your current savings balance: "))
emergency_fund_goal=float(input("Enter Emergency fund goal (recommended 3 months of expenses): "))
student_loan=input("Do yo have a student loan (yes/no): ")
print()

total_montly_expenses= fixed_expanses + variable_expanses
net_savings= montly_income-total_montly_expenses
rate_percentage=(net_savings/(montly_income or 1)) *100
ratio=total_montly_expenses/(montly_income or 1)
three_months_expenses=emergency_fund_goal*3
months_to_reach_fund= int(emergency_fund_goal/(net_savings or 1))
emergency_fund_gap= emergency_fund_goal-current_balance
loan_status=student_loan == "yes"
recommended_min_savings= 0.15 * montly_income* loan_status

criticial=ratio > 0.95
risky=(ratio > 0.85) and (ratio <= 0.95)
acceptable=(ratio > 0.70) and ( ratio <= 0.85)
healthy= ratio <= 0.70
emergency_adequate=current_balance >= emergency_fund_goal
savings_recommended= (student_loan ) and (rate_percentage < 15)



print("=== Student Living Expanses Tracker ===\n")
print(f"Student name: {name} ")
print(f"Loan status:  {loan_status}")
print()
print("Income and expense breakdown (itemized)")
print(f" •Total fixed expenses:     {fixed_expanses:.2f} $")
print(f" •Total variable expenses:  {variable_expanses:.2f} $")
print(f" •Total monthly expanses:   {total_montly_expenses:.2f} $")
print()
print("Saving metrics:")
print(f" •Montly net savings:       {net_savings}")
print(f" •Savings rate percentage:  {rate_percentage} %")
print(f" •Expense-to-income ratio:  {ratio:.2f}")
print(f"Current savings balance:                     {current_balance} $")
print()
print("Emergency fund analysis:")
print(f" •Emergency fund goal (3 months expenses):   {emergency_fund_goal}")
print(f" •Gap remaining:                             {emergency_fund_gap}")
print(f" •Months needed at current rate:             {months_to_reach_fund}")
print()
print("All financial health indicators:")
print(f"Criticial:                {criticial}")
print(f"Risky:                    {risky}")
print(f"Acceptable:               {acceptable}")
print(f"Healthy:                  {healthy}" )
print(f'Emergency fund adequate:  {emergency_adequate}')
print(f"Has student loan:         {student_loan}")
print()
print("Student loan consideration metrics:")
print(f" •Has loan:                    {loan_status}")
print(f" •Recommended minimum savings: {recommended_min_savings}")
print(f" •Meeting recommendation:      {savings_recommended}")
