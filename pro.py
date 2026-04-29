class LOGIN:
   def __init__(self):
     self.userID='building'
     self.password='6701'
   def login(self):
       user = input('Enter userID:')
       pas = input('Enter Password:')
       if user == self.userID and pas == self.password:
          print('LOGIN SUCCESFUL!')
          return True
       else:
          print('INVALID LOGIN!')
          return False
class Project:
    def __init__(self, name):
        self.name = name
        self.customers = []
        self.expenses = []
        self.workers = []
        self.work_times = []
        self.equipments = []

    def add_customer(self):
        cname = input('Enter Customer Name: ')
        contact = input('Enter Contact Number: ')
        self.customers.append({'name': cname, 'contact': contact})
        print('Customer added successfully.')

    def add_expense(self):
        desc = input('Enter Expense Description: ')
        amount = input('Enter Amount: ')
        self.expenses.append({'description': desc, 'amount': amount})
        print('Expense added successfully.')

    def add_worker(self):
        wname = input('Enter Worker Name: ')
        role = input('Enter Worker Role: ')
        self.workers.append({'name': wname, 'role': role})
        print('Worker added successfully.')

    def add_work_time(self):
        wname = input('Enter Worker Name: ')
        hours = input('Enter Hours Worked: ')
        date = input('Enter Date (DD/MM/YYYY): ')
        self.work_times.append({'worker': wname, 'hours': hours, 'date': date})
        print('Work time added successfully.')

    def add_equipment(self):
        ename = input('Enter Equipment Name: ')
        qty = input('Enter Quantity: ')
        self.equipments.append({'equipment': ename, 'quantity': qty})
        print('Equipment added successfully.')

    def view_all_details(self):
        print(f'\n========== Project: {self.name} ==========')

        print('\n--- Customers ---')
        if self.customers:
            for i, c in enumerate(self.customers, 1):
                print(f'  {i}. Name: {c["name"]} | Contact: {c["contact"]}')
        else:
            print('  No customers added.')

        print('\n--- Expenses ---')
        if self.expenses:
            total = 0
            for i, e in enumerate(self.expenses, 1):
                print(f'  {i}. {e["description"]} - Rs. {e["amount"]}')
                try:
                    total += float(e["amount"])
                except ValueError:
                    pass
            print(f'  Total Expenses: Rs. {total}')
        else:
            print('  No expenses added.')

        print('\n--- Workers ---')
        if self.workers:
            for i, w in enumerate(self.workers, 1):
                print(f'  {i}. Name: {w["name"]} | Role: {w["role"]}')
        else:
            print('  No workers added.')

        print('\n--- Work Times ---')
        if self.work_times:
            for i, t in enumerate(self.work_times, 1):
                print(f'  {i}. Worker: {t["worker"]} | Hours: {t["hours"]} | Date: {t["date"]}')
        else:
            print('  No work times added.')

        print('\n--- Equipment ---')
        if self.equipments:
            for i, eq in enumerate(self.equipments, 1):
                print(f'  {i}. Equipment: {eq["equipment"]} | Qty: {eq["quantity"]}')
        else:
            print('  No equipment added.')

        print('\n==========================================')

    def project_menu(self):
        while True:
            print(f'\n--- Project: {self.name} ---')
            print('1. Add Customer')
            print('2. Add Expense')
            print('3. Add Worker')
            print('4. Add Work Time')
            print('5. Add Equipment')
            print('6. View All Details')
            print('7. Back')

            choice = input('Enter Choice: ')

            if choice == '1':
                self.add_customer()
            elif choice == '2':
                self.add_expense()
            elif choice == '3':
                self.add_worker()
            elif choice == '4':
                self.add_work_time()
            elif choice == '5':
                self.add_equipment()
            elif choice == '6':
                self.view_all_details()
            elif choice == '7':
                print('Going back...')
                break
            else:
                print('INVALID CHOICE!')

class CONSTRACK:
    def __init__(self):
       self.auth=LOGIN()
       self.projects = []
    def add_project(self):
       name = input('Enter project Name: ')
       project = Project(name)   
       self.projects.append(project)   
       print('Project added\n')
    def view_project(self):
       if not self.projects:
           print("No projects available.")
           return
       for i, p in enumerate(self.projects, 1):
           print(f"{i}. {p.name}")

       choice1 = int(input('Select Project Number: '))
       if 1 <= choice1 <= len(self.projects):
           self.projects[choice1 - 1].project_menu()
       else:
           print('Invalid project number.')
    def run(self):
        if not self.auth.login():
            return
        while True:
            print('\n--MAINMENU--') 
            print('1.Add Projet')
            print('2.View Project')
            print('3.Exit')
            choice=input('Enter Choice')
            if choice=='1':
                self.add_project()
            elif choice=='2':
                self.view_project()
            elif choice=='3':
                break
            else:
                print('INVALID CHOISE!')
app = CONSTRACK()
app.run()
            