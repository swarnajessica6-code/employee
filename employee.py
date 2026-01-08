# employee.py

def get_employee_details(name, emp_id, department, salary):
    """
    Accepts employee details and returns a formatted string.
    
    Args:
        name (str): Employee's name
        emp_id (str/int): Employee ID
        department (str): Department name
        salary (float/int): Salary amount
    
    Returns:
        str: Formatted employee details
    """
    return (
        f"Employee Details:\n"
        f"Name       : {name}\n"
        f"ID         : {emp_id}\n"
        f"Department : {department}\n"
        f"Salary     : ${salary:.2f}"
    )

# ----------------------------
# Direct execution block
# ----------------------------
if __name__ == "__main__":
    # Sample data for testing
    name = "Alice Johnson"
    emp_id = 101
    department = "IT"
    salary = 75000

    # Call the function and print the formatted details
    print(get_employee_details(name, emp_id, department, salary))
