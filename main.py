from ProjectGit.manager import EmployeeManager

if __name__ == "__main__":
    manager = EmployeeManager()
    manager.load_from_csv("employees.csv")
    print(manager)

    filtered_manager = manager.filter_by_age(30)
    print(f"Сотдруников старше 30: {len(filtered_manager)}")

    manager.sort_by_salary(descending=True)

    manager.save_to_csv("sorted_employees.csv")
    print("Данные сохранены в sorted_employees.csv")