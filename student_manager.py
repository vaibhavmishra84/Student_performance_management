from student import Student
from db_connection import DatabaseConnection
import logging

logger = logging.getLogger(__name__)


class StudentManager:    
    def __init__(self, db_connection):
        self.db = db_connection
    
    def add_student(self, name, roll_no, marks):
        try:
            student = Student(name, roll_no, marks)
            
            query = """
            INSERT INTO students (name, roll_no, marks, grade)
            VALUES (%s, %s, %s, %s)
            """
            
            params = (student.name, student.roll_no, student.marks, student.grade)
            self.db.execute_query(query, params)
            
            logger.info(f"Student {student.name} (Roll: {student.roll_no}) added successfully")
            return True
        
        except ValueError as e:
            logger.error(f"Validation error: {e}")
            raise
        except Exception as e:
            logger.error(f"Error adding student: {e}")
            if "Duplicate entry" in str(e):
                raise ValueError(f"Student with roll number {roll_no} already exists")
            raise
    
    def update_student(self, roll_no, name=None, marks=None):
        try:
            # Get current student
            student_data = self.get_student(roll_no)
            if not student_data:
                raise ValueError(f"Student with roll number {roll_no} not found")
            
            # Use existing values if not provided
            new_name = name if name else student_data['name']
            new_marks = marks if marks is not None else student_data['marks']
            
            # Validate new student data
            student = Student(new_name, roll_no, new_marks)
            
            query = """
            UPDATE students
            SET name = %s, marks = %s, grade = %s
            WHERE roll_no = %s
            """
            
            params = (student.name, student.marks, student.grade, roll_no)
            self.db.execute_query(query, params)
            
            logger.info(f"Student {roll_no} updated successfully")
            return True
        
        except ValueError as e:
            logger.error(f"Update error: {e}")
            raise
        except Exception as e:
            logger.error(f"Error updating student: {e}")
            raise
    
    def delete_student(self, roll_no):
        try:
            student = self.get_student(roll_no)
            if not student:
                raise ValueError(f"Student with roll number {roll_no} not found")
            
            query = "DELETE FROM students WHERE roll_no = %s"
            self.db.execute_query(query, (roll_no,))
            
            logger.info(f"Student {roll_no} deleted successfully")
            return True
        
        except ValueError as e:
            logger.error(f"Delete error: {e}")
            raise
        except Exception as e:
            logger.error(f"Error deleting student: {e}")
            raise
    
    def get_student(self, roll_no):
        try:
            query = "SELECT * FROM students WHERE roll_no = %s"
            result = self.db.execute_query(query, (roll_no,), fetch=True)
            
            if result and len(result) > 0:
                return result[0]
            return None
        
        except Exception as e:
            logger.error(f"Error fetching student: {e}")
            return None
    
    def get_all_students(self):
        try:
            query = "SELECT * FROM students ORDER BY roll_no"
            result = self.db.execute_query(query, fetch=True)
            return result if result else []
        
        except Exception as e:
            logger.error(f"Error fetching all students: {e}")
            return []
    
    def get_students_count(self):
        try:
            query = "SELECT COUNT(*) as count FROM students"
            result = self.db.execute_query(query, fetch=True)
            return result[0]['count'] if result else 0
        
        except Exception as e:
            logger.error(f"Error counting students: {e}")
            return 0
    
    def search_students(self, search_term):
        try:
            query = "SELECT * FROM students WHERE name LIKE %s OR roll_no LIKE %s"
            search_pattern = f"%{search_term}%"
            result = self.db.execute_query(query, (search_pattern, search_pattern), fetch=True)
            return result if result else []
        
        except Exception as e:
            logger.error(f"Error searching students: {e}")
            return []
