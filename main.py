"""
Student Performance Management System - Main Application
A comprehensive system to manage student academic records with database,
analysis, and visualization features.
"""

import sys
import logging
from tabulate import tabulate
import os

from db_connection import DatabaseConnection
from student_manager import StudentManager
from statistics import StatisticsAnalyzer
from visualizer import PerformanceVisualizer
from file_handler import FileHandler

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('student_management.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class StudentManagementSystem:
    """Main application class for Student Performance Management System"""
    
    def __init__(self):
        """Initialize the system"""
        try:
            self.db = DatabaseConnection()
            self.db.connect()
            self.db.select_database()
            self.db.create_students_table()
            self.manager = StudentManager(self.db)
            self.file_handler = FileHandler()
            logger.info("Student Management System initialized successfully")
        except Exception as e:
            print(f"ERROR: Failed to initialize system. {e}")
            sys.exit(1)
    
    def clear_screen(self):
        """Clear console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_menu(self):
        """Display main menu"""
        print("\n" + "=" * 60)
        print("STUDENT PERFORMANCE MANAGEMENT SYSTEM".center(60))
        print("=" * 60)
        print("\n1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. View Student")
        print("5. View All Students")
        print("6. Search Students")
        print("7. View Statistics")
        print("8. Generate Charts")
        print("9. Backup to CSV")
        print("10. Restore from CSV")
        print("11. Exit")
        print("\n" + "-" * 60)
    
    def add_student(self):
        """Add a new student"""
        try:
            print("\n--- Add New Student ---")
            name = input("Enter student name: ").strip()
            roll_no = input("Enter roll number: ").strip()
            marks_input = input("Enter marks (0-100): ").strip()
            
            marks = int(marks_input)
            
            self.manager.add_student(name, roll_no, marks)
            print(f"✓ Student {name} added successfully!")
        
        except ValueError as e:
            print(f"✗ Input Error: {e}")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def update_student(self):
        """Update student information"""
        try:
            print("\n--- Update Student ---")
            roll_no = input("Enter roll number: ").strip()
            
            student = self.manager.get_student(roll_no)
            if not student:
                print(f"✗ Student with roll number {roll_no} not found")
                return
            
            print(f"\nCurrent details: {student}")
            print("\nLeave field empty to keep current value")
            new_name = input("Enter new name (or press Enter to skip): ").strip()
            new_marks_input = input("Enter new marks (or press Enter to skip): ").strip()
            
            new_marks = None
            if new_marks_input:
                new_marks = int(new_marks_input)
            
            self.manager.update_student(roll_no, name=new_name if new_name else None, marks=new_marks)
            print(f"✓ Student {roll_no} updated successfully!")
        
        except ValueError as e:
            print(f"✗ Input Error: {e}")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def delete_student(self):
        """Delete a student"""
        try:
            print("\n--- Delete Student ---")
            roll_no = input("Enter roll number: ").strip()
            
            student = self.manager.get_student(roll_no)
            if not student:
                print(f"✗ Student with roll number {roll_no} not found")
                return
            
            confirm = input(f"Are you sure you want to delete {student['name']}? (yes/no): ").strip().lower()
            if confirm == 'yes':
                if self.manager.delete_student(roll_no):
                    print(f"✓ Student {roll_no} deleted successfully!")
                else:
                    print(f"✗ Failed to delete student {roll_no}")
            else:
                print("✗ Deletion cancelled")
        
        except ValueError as e:
            print(f"✗ Input Error: {e}")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def view_student(self):
        """View a specific student"""
        try:
            print("\n--- View Student ---")
            roll_no = input("Enter roll number: ").strip()
            
            student = self.manager.get_student(roll_no)
            if not student:
                print(f"✗ Student with roll number {roll_no} not found")
                return
            
            self.display_student_table([student])
        
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def view_all_students(self):
        """View all students"""
        try:
            print("\n--- All Students ---")
            students = self.manager.get_all_students()
            
            if not students:
                print("✗ No students found in the database")
                return
            
            self.display_student_table(students)
        
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def display_student_table(self, students):
        """Display students in table format"""
        if not students:
            print("No students to display")
            return
        
        headers = ['Roll No', 'Name', 'Marks', 'Grade']
        rows = []
        
        for student in students:
            rows.append([
                student.get('roll_no', 'N/A'),
                student.get('name', 'N/A'),
                student.get('marks', 'N/A'),
                student.get('grade', 'N/A')
            ])
        
        print("\n" + tabulate(rows, headers=headers, tablefmt='grid'))
        print(f"\nTotal Students: {len(students)}")
    
    def search_students(self):
        """Search students by name or roll number"""
        try:
            print("\n--- Search Students ---")
            search_term = input("Enter search term (name or roll number): ").strip()
            
            if not search_term:
                print("✗ Search term cannot be empty")
                return
            
            results = self.manager.search_students(search_term)
            
            if not results:
                print("✗ No students found matching your search term")
                return
            
            self.display_student_table(results)
        
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def view_statistics(self):
        """View statistical analysis"""
        try:
            print("\n--- Statistics & Analysis ---")
            students = self.manager.get_all_students()
            
            if not students:
                print("✗ No students found for analysis")
                return
            
            analyzer = StatisticsAnalyzer(students)
            stats = analyzer.get_summary_statistics()
            
            if not stats:
                print("✗ Error calculating statistics")
                return
            
            print("\n" + "=" * 60)
            print("STATISTICAL ANALYSIS".center(60))
            print("=" * 60)
            
            print(f"\nTotal Students: {stats.get('total_students', 'N/A')}")
            print(f"Mean Marks: {stats.get('mean', 'N/A')}")
            print(f"Median Marks: {stats.get('median', 'N/A')}")
            print(f"Mode Marks: {stats.get('mode', 'N/A')}")
            print(f"Standard Deviation: {stats.get('std_deviation', 'N/A')}")
            print(f"Minimum Marks: {stats.get('min_marks', 'N/A')}")
            print(f"Maximum Marks: {stats.get('max_marks', 'N/A')}")
            
            print("\n--- Grade Distribution ---")
            if stats.get('grade_distribution'):
                for grade, count in sorted(stats['grade_distribution'].items()):
                    print(f"  Grade {grade}: {count} students")
            
            print("\n--- Marks Distribution (by Range) ---")
            if stats.get('marks_distribution'):
                for range_label, count in stats['marks_distribution'].items():
                    if count > 0:
                        print(f"  {range_label}: {count} students")
            
            # Display topper
            topper = analyzer.get_topper()
            if topper:
                print(f"\n--- Topper ---")
                print(f"  Name: {topper.get('name')}")
                print(f"  Roll No: {topper.get('roll_no')}")
                print(f"  Marks: {topper.get('marks')}")
                print(f"  Grade: {topper.get('grade')}")
            
            # Display top 5 students
            print(f"\n--- Top 5 Students ---")
            toppers = analyzer.get_toppers_list(5)
            if toppers:
                self.display_student_table(toppers)
            else:
                print("No toppers to display.")

            # Export statistics option
            export_choice = input("\nExport statistics to file? (yes/no): ").strip().lower()
            if export_choice == 'yes':
                filepath = self.file_handler.export_statistics(stats)
                if filepath:
                    print(f"✓ Statistics exported to: {filepath}")
        
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def generate_charts(self):
        """Generate visualization charts"""
        try:
            print("\n--- Generate Charts ---")
            students = self.manager.get_all_students()
            
            if not students:
                print("✗ No students found for visualization")
                return
            
            print("Generating charts...")
            visualizer = PerformanceVisualizer(students, self.file_handler.backup_dir)
            
            print("\n1. Marks Distribution Histogram")
            print("2. Grade Distribution Pie Chart")
            print("3. Marks by Range Bar Chart")
            print("4. Top Students Bar Chart")
            print("5. Generate All Charts")
            
            choice = input("\nSelect chart (1-5): ").strip()
            
            if choice == '1':
                filepath = visualizer.plot_marks_distribution()
                if filepath:
                    print(f"✓ Chart saved to: {filepath}")
            elif choice == '2':
                filepath = visualizer.plot_grade_distribution()
                if filepath:
                    print(f"✓ Chart saved to: {filepath}")
            elif choice == '3':
                filepath = visualizer.plot_marks_by_range()
                if filepath:
                    print(f"✓ Chart saved to: {filepath}")
            elif choice == '4':
                filepath = visualizer.plot_top_students()
                if filepath:
                    print(f"✓ Chart saved to: {filepath}")
            elif choice == '5':
                files = visualizer.generate_all_charts()
                print(f"✓ Generated {len(files)} charts successfully!")
                for file in files:
                    print(f"  - {file}")
            else:
                print("✗ Invalid choice")
        
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def backup_to_csv(self):
        """Backup students to CSV file"""
        try:
            print("\n--- Backup to CSV ---")
            students = self.manager.get_all_students()
            
            if not students:
                print("✗ No students to backup")
                return
            
            filepath = self.file_handler.backup_to_csv(students)
            if filepath:
                print(f"✓ Backup created successfully: {filepath}")
            else:
                print("✗ Failed to create backup")
        
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def restore_from_csv(self):
        """Restore students from CSV file"""
        try:
            print("\n--- Restore from CSV ---")
            
            backups = self.file_handler.get_backup_list()
            if not backups:
                print("✗ No backup files found")
                return
            
            print("\nAvailable backups:")
            for i, backup in enumerate(backups, 1):
                print(f"{i}. {backup['filename']} ({backup['size']} bytes) - Modified: {backup['modified']}")
            
            choice = input("\nSelect backup to restore (number or full path): ").strip()
            
            # Check if it's a number
            try:
                idx = int(choice) - 1
                if 0 <= idx < len(backups):
                    filepath = backups[idx]['path']
                else:
                    print("✗ Invalid choice")
                    return
            except ValueError:
                filepath = choice
            
            students = self.file_handler.restore_from_csv(filepath)
            if not students:
                print("✗ Failed to restore from CSV")
                return
            
            confirm = input(f"This will add {len(students)} students. Continue? (yes/no): ").strip().lower()
            if confirm != 'yes':
                print("✗ Restore cancelled")
                return
            
            added = 0
            skipped = 0
            for student in students:
                try:
                    self.manager.add_student(student['name'], student['roll_no'], student['marks'])
                    added += 1
                except ValueError as e:
                    logger.warning(f"Skipping student due to validation error: {e}")
                    skipped += 1
                except Exception as e:
                    logger.error(f"An unexpected error occurred while adding a student: {e}")
                    skipped += 1
            
            print(f"✓ Restored {added} students, skipped {skipped} duplicates or invalid entries")
        
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def run(self):
        """Run the main application loop"""
        self.clear_screen()
        print("\n" + "=" * 60)
        print("STUDENT PERFORMANCE MANAGEMENT SYSTEM".center(60))
        print("=" * 60)
        print("\nSystem initialized successfully. Type 'help' for menu.\n")
        
        while True:
            try:
                self.display_menu()
                choice = input("Select option (1-11): ").strip()
                
                if choice == '1':
                    self.add_student()
                elif choice == '2':
                    self.update_student()
                elif choice == '3':
                    self.delete_student()
                elif choice == '4':
                    self.view_student()
                elif choice == '5':
                    self.view_all_students()
                elif choice == '6':
                    self.search_students()
                elif choice == '7':
                    self.view_statistics()
                elif choice == '8':
                    self.generate_charts()
                elif choice == '9':
                    self.backup_to_csv()
                elif choice == '10':
                    self.restore_from_csv()
                elif choice == '11':
                    print("\n✓ Thank you for using Student Performance Management System!")
                    self.db.disconnect()
                    break
                else:
                    print("✗ Invalid option. Please select 1-11.")
            
            except KeyboardInterrupt:
                print("\n\n✗ Program interrupted by user")
                self.db.disconnect()
                break
            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                print(f"✗ Unexpected error: {e}")


def main():
    """Main entry point"""
    try:
        system = StudentManagementSystem()
        system.run()
    except ImportError as e:
        print(f"ERROR: Missing required module: {e}")
        print("Please install required packages using: pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        print(f"FATAL ERROR: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
