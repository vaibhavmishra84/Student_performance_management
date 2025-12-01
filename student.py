class Student:
    
    def __init__(self, name, roll_no, marks):
        self.name = self._validate_name(name)
        self.roll_no = self._validate_roll_no(roll_no)
        self.marks = self._validate_marks(marks)
        self.grade = self._calculate_grade(self.marks)
    
    @staticmethod
    def _validate_name(name):
        if not name or not isinstance(name, str):
            raise ValueError("Name must be a non-empty string")
        if len(name.strip()) < 2:
            raise ValueError("Name must be at least 2 characters long")
        if not name.replace(" ", "").replace("-", "").isalpha():
            raise ValueError("Name can only contain letters, spaces, and hyphens")
        return name.strip()
    
    @staticmethod
    def _validate_roll_no(roll_no):
        if not roll_no or not isinstance(roll_no, str):
            raise ValueError("Roll number must be a non-empty string")
        if len(roll_no.strip()) < 1:
            raise ValueError("Roll number cannot be empty")
        return roll_no.strip()
    
    @staticmethod
    def _validate_marks(marks):
        try:
            marks = int(marks)
            if marks < 0 or marks > 100:
                raise ValueError("Marks must be between 0 and 100")
            return marks
        except ValueError as e:
            if "between 0 and 100" in str(e):
                raise
            raise ValueError("Marks must be a valid integer between 0 and 100")
    
    @staticmethod
    def _calculate_grade(marks):
        if marks >= 90:
            return 'A'
        elif marks >= 80:
            return 'B'
        elif marks >= 70:
            return 'C'
        elif marks >= 60:
            return 'D'
        else:
            return 'F'
    
    def update_marks(self, new_marks):
        self.marks = self._validate_marks(new_marks)
        self.grade = self._calculate_grade(self.marks)
    
    def __str__(self):
        return f"Name: {self.name}, Roll No: {self.roll_no}, Marks: {self.marks}, Grade: {self.grade}"
    
    def __repr__(self):
        return f"Student(name='{self.name}', roll_no='{self.roll_no}', marks={self.marks}, grade='{self.grade}')"
    
    def to_dict(self):
        return {
            'name': self.name,
            'roll_no': self.roll_no,
            'marks': self.marks,
            'grade': self.grade
        }
