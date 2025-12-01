import pandas as pd
import logging

logger = logging.getLogger(__name__)


class StatisticsAnalyzer:

    def __init__(self, students_list):

        self.students_list = students_list
        self.df = self._create_dataframe()
    
    def _create_dataframe(self):

        try:
            if not self.students_list:
                return pd.DataFrame()
            
            df = pd.DataFrame(self.students_list)
            return df
        except Exception as e:
            logger.error(f"Error creating DataFrame: {e}")
            return pd.DataFrame()
    
    def get_mean_marks(self):

        try:
            if self.df.empty:
                logger.warning("No student data available for mean calculation")
                return 0
            return round(self.df['marks'].mean(), 2)
        except Exception as e:
            logger.error(f"Error calculating mean: {e}")
            return 0
    
    def get_median_marks(self):
        try:
            if self.df.empty:
                logger.warning("No student data available for median calculation")
                return 0
            return round(self.df['marks'].median(), 2)
        except Exception as e:
            logger.error(f"Error calculating median: {e}")
            return 0
    
    def get_mode_marks(self):
        try:
            if self.df.empty:
                logger.warning("No student data available for mode calculation")
                return 0
            mode_result = self.df['marks'].mode()
            if len(mode_result) > 0:
                return mode_result[0]
            return 0
        except Exception as e:
            logger.error(f"Error calculating mode: {e}")
            return 0
    
    def get_std_deviation(self):
        try:
            if self.df.empty or len(self.df) < 2:
                logger.warning("Insufficient data for standard deviation")
                return 0
            return round(self.df['marks'].std(), 2)
        except Exception as e:
            logger.error(f"Error calculating standard deviation: {e}")
            return 0
    
    def get_min_marks(self):
        try:
            if self.df.empty:
                return 0
            return self.df['marks'].min()
        except Exception as e:
            logger.error(f"Error calculating minimum: {e}")
            return 0
    
    def get_max_marks(self):
        try:
            if self.df.empty:
                return 0
            return self.df['marks'].max()
        except Exception as e:
            logger.error(f"Error calculating maximum: {e}")
            return 0
    
    def get_topper(self):
        try:
            if self.df.empty:
                return None
            topper = self.df.loc[self.df['marks'].idxmax()]
            return topper.to_dict()
        except Exception as e:
            logger.error(f"Error finding topper: {e}")
            return None
    
    def get_toppers_list(self, count=5):
        try:
            if self.df.empty:
                return []
            
            top_students = self.df.nlargest(count, 'marks')
            return top_students.to_dict('records')
        except Exception as e:
            logger.error(f"Error getting toppers list: {e}")
            return []
    
    def get_grade_distribution(self):
        try:
            if self.df.empty:
                return {}
            
            grade_dist = self.df['grade'].value_counts().to_dict()
            return dict(sorted(grade_dist.items()))
        except Exception as e:
            logger.error(f"Error calculating grade distribution: {e}")
            return {}
    
    def get_marks_distribution_by_range(self):
        try:
            if self.df.empty:
                return {}
            
            bins = [0, 20, 40, 60, 80, 100]
            labels = ['0-20', '20-40', '40-60', '60-80', '80-100']
            
            dist = pd.cut(self.df['marks'], bins=bins, labels=labels, include_lowest=True)
            range_dist = dist.value_counts().sort_index().to_dict()
            return range_dist
        except Exception as e:
            logger.error(f"Error calculating marks distribution: {e}")
            return {}
    
    def get_student_percentile(self, student_marks):
        try:
            if self.df.empty:
                return 0
            
            percentile = (self.df['marks'] < student_marks).sum() / len(self.df) * 100
            return round(percentile, 2)
        except Exception as e:
            logger.error(f"Error calculating percentile: {e}")
            return 0
    
    def get_summary_statistics(self):
        try:
            return {
                'total_students': len(self.df),
                'mean': self.get_mean_marks(),
                'median': self.get_median_marks(),
                'mode': self.get_mode_marks(),
                'std_deviation': self.get_std_deviation(),
                'min_marks': self.get_min_marks(),
                'max_marks': self.get_max_marks(),
                'grade_distribution': self.get_grade_distribution(),
                'marks_distribution': self.get_marks_distribution_by_range()
            }
        except Exception as e:
            logger.error(f"Error calculating summary statistics: {e}")
            return {}
