import csv
import os
from datetime import datetime
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class FileHandler:
    def __init__(self, backup_dir='backups'):

        self.backup_dir = backup_dir
        Path(self.backup_dir).mkdir(parents=True, exist_ok=True)
    
    def backup_to_csv(self, students_list, filename=None):
        try:
            if not students_list:
                logger.warning("No students to backup")
                return None
            
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"students_backup_{timestamp}.csv"
            
            filepath = os.path.join(self.backup_dir, filename)
            
            # Define CSV headers
            headers = ['name', 'roll_no', 'marks', 'grade', 'created_at', 'updated_at']
            
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=headers, extrasaction='ignore')
                writer.writeheader()
                writer.writerows(students_list)
            
            logger.info(f"Backup created successfully: {filepath}")
            return filepath
        
        except Exception as e:
            logger.error(f"Error creating backup: {e}")
            return None
    
    def restore_from_csv(self, filepath):
        try:
            if not os.path.exists(filepath):
                logger.error(f"File not found: {filepath}")
                return None
            
            students = []
            
            with open(filepath, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    # Validate essential fields
                    if all(key in row for key in ['name', 'roll_no', 'marks', 'grade']):
                        try:
                            row['marks'] = int(row['marks'])
                            students.append(row)
                        except ValueError:
                            logger.warning(f"Skipping row with invalid marks: {row}")
                            continue
            
            logger.info(f"Restored {len(students)} students from {filepath}")
            return students if students else None
        
        except Exception as e:
            logger.error(f"Error restoring from CSV: {e}")
            return None
    
    def export_statistics(self, statistics_dict, filename=None):
        try:
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"statistics_{timestamp}.txt"
            
            filepath = os.path.join(self.backup_dir, filename)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write("=" * 60 + "\n")
                f.write("STUDENT PERFORMANCE STATISTICS\n")
                f.write("=" * 60 + "\n\n")
                
                f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                
                for key, value in statistics_dict.items():
                    f.write(f"{key.replace('_', ' ').title()}: {value}\n")
            
            logger.info(f"Statistics exported to: {filepath}")
            return filepath
        
        except Exception as e:
            logger.error(f"Error exporting statistics: {e}")
            return None
    
    def get_backup_list(self):
        try:
            backups = []
            if os.path.exists(self.backup_dir):
                for file in os.listdir(self.backup_dir):
                    if file.endswith('.csv'):
                        file_path = os.path.join(self.backup_dir, file)
                        file_size = os.path.getsize(file_path)
                        file_time = datetime.fromtimestamp(os.path.getmtime(file_path))
                        backups.append({
                            'filename': file,
                            'path': file_path,
                            'size': file_size,
                            'modified': file_time
                        })
            
            # Sort by modified time (newest first)
            backups.sort(key=lambda x: x['modified'], reverse=True)
            return backups
        
        except Exception as e:
            logger.error(f"Error getting backup list: {e}")
            return []
    
    def delete_backup(self, filename):
        try:
            filepath = os.path.join(self.backup_dir, filename)
            if os.path.exists(filepath):
                os.remove(filepath)
                logger.info(f"Backup deleted: {filename}")
                return True
            else:
                logger.warning(f"Backup file not found: {filename}")
                return False
        
        except Exception as e:
            logger.error(f"Error deleting backup: {e}")
            return False
    
    def export_to_csv(self, students_list, filename='students_export.csv'):
        return self.backup_to_csv(students_list, filename)
