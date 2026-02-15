import ast
import csv
import sys
import ollama

def check_sys_argv():
    if len(sys.argv) > 1:
        # sys.argv[1][-3:].lower()
        if not sys.argv[1].endswith(".csv"):
            print("The file is not a type of .csv")
            sys.exit()
        else:
            return sys.argv[1]
    else: 
        print("Please provide a file name")
        sys.exit()

def generate_categories(descriptions):
    print("Creating categories based on descriptions")
    response = ollama.generate(
        model="deep_array_smart",
        think=False,
        prompt=f"{descriptions}"
    )
    return response.response

def calculate_top_category_generated(categories):

    if isinstance(categories, str):
        # converts string represantation of a list into list
        categories = ast.literal_eval(categories)

    dict = {}
    for cat in categories:
        if cat in dict:
            dict[cat] += 1
        else:
            dict[cat] = 1
    return dict

def get_descriptions(raw_csv):
    descriptions = []
    for row in raw_csv:
            descriptions.append(row['Description'])
    return descriptions

def read_csv(raw_csv):
    my_list = []
    with open(raw_csv, mode='r') as file:
        csvFile = csv.DictReader(file)
        for lines in csvFile:
            my_list.append(lines)
           
    return my_list

def check_column(column, csv_file):
    is_category = False
    for line in csv_file:
        if column in line:
            is_category = True
        else:
            pass
    return is_category

def calculate_amount(csv, threshold=100):
    income = 0
    expenses = 0
    big_expenses = []
    for lines in csv:
        amount = float(lines['Amount'])
        if amount>0:
            income += amount
        elif abs(amount) > threshold:
            big_expenses.append({f"{lines['Description']}": f"{amount}"})
            expenses += abs(amount)
        else:
            expenses += abs(amount)
    
    summary = {
        "income":income, 
        "expenses": expenses,
        "big_expenses": big_expenses,
        "threshold_exceeded": len(big_expenses),
        "net_cash_flow": '{:,.2f}'.format(income-expenses)}

    return summary

def calculate_spending_by_category(rows):
    categories = {}
    for lines in rows:
        
        amount = float(lines['Amount'])
        cat = lines["Category"]

        if not cat in categories:
            if amount > 0:
                pass
            else:
                categories[cat] = abs(amount)
        else:
            categories[cat] = categories[cat] + abs(amount) 

    total = sum(categories.values())

    for cat in categories:
        rounding = round(categories[cat], 2)
        percentage = round((categories[cat]/total) * 100, 2)
        categories[cat] = [rounding, percentage]

    #!!!
    categories = dict(sorted(categories.items(), key=lambda x: x[0], reverse = True)) 
    return categories

def print_top_categories(categories: dict):
    i = 1
    for cat in categories:
        print(f"{i}) {cat} - {categories[cat]} ")
        i += 1

def main():
    csv_name = check_sys_argv()
    csv_data = (read_csv(csv_name))
    is_category = check_column("Category", csv_data)

    expenses = calculate_amount(csv_data)
    print(expenses)

    print("########")    
    if (is_category == True):
        top_categories = calculate_spending_by_category(csv_data)
        print_top_categories(top_categories)
    else:
        descriptions_array = get_descriptions(csv_data)
        generated_categories = generate_categories(descriptions_array)
        print(calculate_top_category_generated(generated_categories))
    
main()

# Extracting csv file
# script_dir = os.path.dirname(os.path.abspath(__file__))
# file_path = os.path.join(script_dir, f"{sys.argv[1]}")



# csv_file = ""
# Processing data

# Manipulate data

# Make the summary

# Print out the result