#Employee Salary Calculator

class SalaryCalculator:
    def __init__(self, basic_salary, hra_percent=40, da_percent=20, 
                 pf_percent=12, professional_tax=200, income_tax_percent=10):
        """
        Initialize salary calculator with basic salary and default percentages
        
        Args:
            basic_salary: Basic salary amount
            hra_percent: House Rent Allowance percentage (default 40%)
            da_percent: Dearness Allowance percentage (default 20%)
            pf_percent: Provident Fund percentage (default 12%)
            professional_tax: Fixed professional tax amount (default 200)
            income_tax_percent: Income tax percentage (default 10%)
        """
        self.basic_salary = basic_salary
        self.hra_percent = hra_percent
        self.da_percent = da_percent
        self.pf_percent = pf_percent
        self.professional_tax = professional_tax
        self.income_tax_percent = income_tax_percent
    
    def calculate_hra(self):
        """Calculate House Rent Allowance"""
        return (self.basic_salary * self.hra_percent) / 100
    
    def calculate_da(self):
        """Calculate Dearness Allowance"""
        return (self.basic_salary * self.da_percent) / 100
    
    def calculate_gross_salary(self):
        """Calculate Gross Salary (Basic + HRA + DA)"""
        return self.basic_salary + self.calculate_hra() + self.calculate_da()
    
    def calculate_pf(self):
        """Calculate Provident Fund deduction"""
        return (self.basic_salary * self.pf_percent) / 100
    
    def calculate_income_tax(self):
        """Calculate Income Tax on gross salary"""
        gross = self.calculate_gross_salary()
        return (gross * self.income_tax_percent) / 100
    
    def calculate_total_deductions(self):
        """Calculate total deductions"""
        return (self.calculate_pf() + 
                self.professional_tax + 
                self.calculate_income_tax())
    
    def calculate_net_salary(self):
        """Calculate Net Salary (Gross - Deductions)"""
        return self.calculate_gross_salary() - self.calculate_total_deductions()
    
    def display_salary_slip(self, employee_name="Employee"):
        """Display detailed salary slip"""
        print("\n" + "="*50)
        print(f"{'SALARY SLIP':^50}")
        print("="*50)
        print(f"Employee Name: {employee_name}")
        print("-"*50)
        
        print("\nEARNINGS:")
        print(f"  Basic Salary:        ₹{self.basic_salary:,.2f}")
        print(f"  HRA ({self.hra_percent}%):           ₹{self.calculate_hra():,.2f}")
        print(f"  DA ({self.da_percent}%):            ₹{self.calculate_da():,.2f}")
        print(f"  {'':21}{'-'*15}")
        print(f"  Gross Salary:        ₹{self.calculate_gross_salary():,.2f}")
        
        print("\nDEDUCTIONS:")
        print(f"  Provident Fund ({self.pf_percent}%): ₹{self.calculate_pf():,.2f}")
        print(f"  Professional Tax:    ₹{self.professional_tax:,.2f}")
        print(f"  Income Tax ({self.income_tax_percent}%):    ₹{self.calculate_income_tax():,.2f}")
        print(f"  {'':21}{'-'*15}")
        print(f"  Total Deductions:    ₹{self.calculate_total_deductions():,.2f}")
        
        print("\n" + "="*50)
        print(f"  NET SALARY:          ₹{self.calculate_net_salary():,.2f}")
        print("="*50 + "\n")


def main():
    """Main function to run the salary calculator"""
    print("="*50)
    print(f"{'EMPLOYEE SALARY CALCULATOR':^50}")
    print("="*50)
    
    try:
        # Get employee details
        employee_name = input("\nEnter Employee Name: ")
        basic_salary = float(input("Enter Basic Salary: ₹"))
        
        # Optional: Custom percentages
        print("\nUse default deduction rates? (y/n): ", end="")
        use_default = input().lower()
        
        if use_default == 'n':
            hra = float(input("Enter HRA percentage (default 40): ") or 40)
            da = float(input("Enter DA percentage (default 20): ") or 20)
            pf = float(input("Enter PF percentage (default 12): ") or 12)
            pt = float(input("Enter Professional Tax (default 200): ") or 200)
            tax = float(input("Enter Income Tax percentage (default 10): ") or 10)
            
            calculator = SalaryCalculator(basic_salary, hra, da, pf, pt, tax)
        else:
            calculator = SalaryCalculator(basic_salary)
        
        # Display salary slip
        calculator.display_salary_slip(employee_name)
        
        # Ask if user wants to calculate another salary
        print("Calculate another salary? (y/n): ", end="")
        if input().lower() == 'y':
            main()
        else:
            print("\nThank you for using the Salary Calculator!")
            
    except ValueError:
        print("\n❌ Invalid input! Please enter numeric values.")
        print("Please try again.\n")
        main()
    except KeyboardInterrupt:
        print("\n\nProgram terminated by user.")


if __name__ == "__main__":
    main()