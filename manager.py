import models
import csv
class EmployeeManager:
    def __init__(self):
        self.employees = []
    def load_from_csv(self,filename):
        try:
            with open(filename, "r", encoding="utf-8") as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    emp = models.Employee.from_dict(row)
                    self.employees.append(emp)
        except FileNotFoundError:
            print("Файл не найден")
    def filter_by_age(self, min_age):
        new_manager = EmployeeManager()
        new_manager.employees = [emp for emp in self.employees if emp.age >= min_age]
        return new_manager
    def sort_by_salary(self, descending=True):
        self.employees.sort(key = lambda emp:emp.salary, reverse = descending)
    def save_to_csv(self, filename):
        if not self.employees:
            print ("Нет данных для сохранения")
            return
        with open(filename, "w", newline='', encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=["name", "age", "city", "salary"])
            writer.writeheader()
            for emp in self.employees:
                writer.writerow(emp.to_dict())
    def __len__(self):
        return len(self.employees)
    def __str__(self):
        return f"Менеджер: {len(self.employees)} сотрудников"

