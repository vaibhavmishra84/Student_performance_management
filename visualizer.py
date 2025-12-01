import matplotlib.pyplot as plt
import pandas as pd
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class PerformanceVisualizer:
    def __init__(self, students_list, output_dir='backups'):
        self.students_list = students_list
        self.output_dir = output_dir
        self.df = self._create_dataframe()
        Path(self.output_dir).mkdir(parents=True, exist_ok=True)
    
    def _create_dataframe(self):
        try:
            if not self.students_list:
                return pd.DataFrame()
            return pd.DataFrame(self.students_list)
        except Exception as e:
            logger.error(f"Error creating DataFrame: {e}")
            return pd.DataFrame()
    
    def plot_marks_distribution(self, save=True, show=False):
        try:
            if self.df.empty:
                logger.warning("No student data available for visualization")
                return None
            
            plt.figure(figsize=(10, 6))
            plt.hist(self.df['marks'], bins=10, color='skyblue', edgecolor='black', alpha=0.7)
            plt.xlabel('Marks', fontsize=12, fontweight='bold')
            plt.ylabel('Number of Students', fontsize=12, fontweight='bold')
            plt.title('Distribution of Student Marks', fontsize=14, fontweight='bold')
            plt.grid(axis='y', alpha=0.3)
            
            # Add mean and median lines
            mean_val = self.df['marks'].mean()
            median_val = self.df['marks'].median()
            plt.axvline(mean_val, color='red', linestyle='--', linewidth=2, label=f'Mean: {mean_val:.2f}')
            plt.axvline(median_val, color='green', linestyle='--', linewidth=2, label=f'Median: {median_val:.2f}')
            plt.legend()
            
            plt.tight_layout()
            
            if save:
                filename = f'{self.output_dir}/marks_distribution.png'
                plt.savefig(filename, dpi=300, bbox_inches='tight')
                logger.info(f"Marks distribution chart saved to {filename}")
                return filename
            
            if show:
                plt.show()
            
            plt.close()
            return None
        
        except Exception as e:
            logger.error(f"Error plotting marks distribution: {e}")
            return None
    
    def plot_grade_distribution(self, save=True, show=False):
        try:
            if self.df.empty:
                logger.warning("No student data available")
                return None
            
            grade_counts = self.df['grade'].value_counts().sort_index()
            
            plt.figure(figsize=(10, 8))
            colors = ['#ff9999', '#ffcc99', '#99ccff', '#99ff99', '#ff99cc']
            plt.pie(grade_counts.values, labels=grade_counts.index, autopct='%1.1f%%',
                   colors=colors[:len(grade_counts)], startangle=90)
            plt.title('Distribution of Grades', fontsize=14, fontweight='bold')
            plt.axis('equal')
            
            plt.tight_layout()
            
            if save:
                filename = f'{self.output_dir}/grade_distribution.png'
                plt.savefig(filename, dpi=300, bbox_inches='tight')
                logger.info(f"Grade distribution chart saved to {filename}")
                return filename
            
            if show:
                plt.show()
            
            plt.close()
            return None
        
        except Exception as e:
            logger.error(f"Error plotting grade distribution: {e}")
            return None
    
    def plot_marks_by_range(self, save=True, show=False):
        try:
            if self.df.empty:
                logger.warning("No student data available")
                return None
            
            bins = [0, 20, 40, 60, 80, 100]
            labels = ['0-20', '20-40', '40-60', '60-80', '80-100']
            
            range_dist = pd.cut(self.df['marks'], bins=bins, labels=labels, include_lowest=True)
            range_counts = range_dist.value_counts().sort_index()
            
            plt.figure(figsize=(10, 6))
            bars = plt.bar(range_counts.index, range_counts.values, color='lightcoral', edgecolor='black', alpha=0.7)
            
            # Add value labels on bars
            for bar in bars:
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2., height,
                        f'{int(height)}', ha='center', va='bottom', fontweight='bold')
            
            plt.xlabel('Marks Range', fontsize=12, fontweight='bold')
            plt.ylabel('Number of Students', fontsize=12, fontweight='bold')
            plt.title('Student Distribution by Marks Range', fontsize=14, fontweight='bold')
            plt.grid(axis='y', alpha=0.3)
            
            plt.tight_layout()
            
            if save:
                filename = f'{self.output_dir}/marks_by_range.png'
                plt.savefig(filename, dpi=300, bbox_inches='tight')
                logger.info(f"Marks by range chart saved to {filename}")
                return filename
            
            if show:
                plt.show()
            
            plt.close()
            return None
        
        except Exception as e:
            logger.error(f"Error plotting marks by range: {e}")
            return None
    
    def plot_top_students(self, top_n=10, save=True, show=False):
        try:
            if self.df.empty:
                logger.warning("No student data available")
                return None
            
            top_students = self.df.nlargest(top_n, 'marks')
            
            plt.figure(figsize=(12, 6))
            bars = plt.barh(range(len(top_students)), top_students['marks'].values, color='mediumseagreen', alpha=0.7)
            plt.yticks(range(len(top_students)), top_students['name'].values)
            
            # Add value labels on bars
            for i, (idx, row) in enumerate(top_students.iterrows()):
                plt.text(row['marks'], i, f" {row['marks']}", va='center', fontweight='bold')
            
            plt.xlabel('Marks', fontsize=12, fontweight='bold')
            plt.title(f'Top {top_n} Students by Marks', fontsize=14, fontweight='bold')
            plt.grid(axis='x', alpha=0.3)
            
            plt.tight_layout()
            
            if save:
                filename = f'{self.output_dir}/top_students.png'
                plt.savefig(filename, dpi=300, bbox_inches='tight')
                logger.info(f"Top students chart saved to {filename}")
                return filename
            
            if show:
                plt.show()
            
            plt.close()
            return None
        
        except Exception as e:
            logger.error(f"Error plotting top students: {e}")
            return None
    
    def generate_all_charts(self):
        try:
            files = []
            
            marks_chart = self.plot_marks_distribution()
            if marks_chart:
                files.append(marks_chart)
            
            grade_chart = self.plot_grade_distribution()
            if grade_chart:
                files.append(grade_chart)
            
            range_chart = self.plot_marks_by_range()
            if range_chart:
                files.append(range_chart)
            
            top_chart = self.plot_top_students()
            if top_chart:
                files.append(top_chart)
            
            logger.info(f"Generated {len(files)} charts successfully")
            return files
        
        except Exception as e:
            logger.error(f"Error generating all charts: {e}")
            return []
