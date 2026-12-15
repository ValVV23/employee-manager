class Employee:
    def __init__(self, name, age, city, salary):
        self.name = name
        self.age = age
        self.city = city
        self.salary = salary
    @property
    def age(self):
        return self.__age
    @property
    def salary(self):
        return self.__salary
    @age.setter
    def age(self, new_age):
        if new_age < 18 or new_age > 100:
            raise ValueError("Возраст не может быть меньше 18 и больше 100")
        self.__age = new_age
    @salary.setter
    def salary(self, new_salary):
        if new_salary < 0:
            raise ValueError("Зарплата не может быть отрицательной")
        self.__salary = new_salary
    def __str__(self):
        return f"{self.name}, {self.age}, {self.city}, {self.salary}"
    def to_dict(self):
        return {"name": self.name, "age": self.age, "city": self.city, "salary": self.salary}
    @classmethod
    def from_dict(cls, data: dict):
        return cls(data["name"], int(data["age"]), data["city"], int(data["salary"]))