from dataclasses import dataclass, field

@dataclass
class Employee:
    name: str
    emp_id: str
    shifts_worked: int = 0
    ratings: list = field(default_factory=list)

    def log_shift(self, rating: int):
        self.shifts_worked += 1
        self.ratings.append(rating)

    def avg_rating(self) -> float:
        if self.ratings == []:
            return 0.0
        return sum(self.ratings) / len(self.ratings)


@dataclass
class Department:
    dept_name: str
    manager: str
    headcount: int
    employees: list = field(default_factory=list)
    staff_count: int = field(init=False)

    def __post_init__(self):
        self.staff_count = len(self.employees)

    def hire(self, employee: Employee) -> bool:
        if self.staff_count < self.headcount:
            self.employees.append(employee)
            self.staff_count += 1
            return True
        return False

    def star_employee(self) -> str:
        if len(self.employees) == 0:
            return "No data"

        best = None
        best_avg = 0

        for e in self.employees:
            avg = e.avg_rating()
            if avg > best_avg:
                best_avg = avg
                best = e

        if best is None or best_avg == 0:
            return "No data"

        return best.name

    def dept_stats(self) -> str:
        text = f"{self.dept_name} ({self.manager}):\n"

        for e in self.employees:
            avg = round(e.avg_rating(), 1)
            text += f"  {e.name} - {e.shifts_worked} shifts, avg {avg} rating\n"

        text += f"Staff: {self.staff_count}/{self.headcount}"
        return text
   
e1 = Employee("Maya", "E201")
e2 = Employee("Ryan", "E202")
e3 = Employee("Zara", "E203")

e1.log_shift(4)
e1.log_shift(5)
e1.log_shift(3)
e2.log_shift(5)
e2.log_shift(5)
e3.log_shift(2)

d = Department("Engineering", "Dr. Patel", 3)
print(d.hire(e1))
print(d.hire(e2))
print(d.hire(e3))
print(d.hire(Employee("Leo", "E204")))
print(d.staff_count)
print(d.star_employee())
print(d.dept_stats())
