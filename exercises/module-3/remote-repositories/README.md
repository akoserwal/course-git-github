# Exercise 3.1: Remote Repositories

**Objective**: Master working with remote repositories, connecting local work to GitHub, and managing distributed development.

**Estimated Time**: 50 minutes

**Prerequisites**: 
- Completed Module 1 and 2 exercises
- GitHub account created and SSH keys configured
- Understanding of local Git workflows

## Learning Goals

By completing this exercise, you will:
- Connect local repositories to GitHub remotes
- Practice pushing and pulling with remote repositories
- Understand upstream/downstream relationships
- Handle remote branch management
- Experience distributed development workflows

## Step-by-Step Instructions

### Step 1: Prepare Local Repository

1. **Create a Python data analysis project:**
   ```bash
   mkdir data-analysis-toolkit
   cd data-analysis-toolkit
   git init
   ```

2. **Set up project structure:**
   ```python
   # analyzer.py
   """
   Data Analysis Toolkit
   Demonstrates remote repository workflows with Python data processing.
   """
   
   import json
   import csv
   import statistics
   from datetime import datetime
   from typing import List, Dict, Any
   
   class DataAnalyzer:
       """Core data analysis functionality."""
       
       def __init__(self):
           self.data = []
           self.metadata = {
               'created': datetime.now().isoformat(),
               'version': '1.0.0',
               'records_count': 0
           }
       
       def load_from_csv(self, filename: str) -> None:
           """Load data from CSV file."""
           try:
               with open(filename, 'r', newline='') as csvfile:
                   reader = csv.DictReader(csvfile)
                   self.data = list(reader)
                   self.metadata['records_count'] = len(self.data)
                   self.metadata['source'] = filename
                   print(f"Loaded {len(self.data)} records from {filename}")
               except FileNotFoundError:
                   print(f"Error: File {filename} not found")
               except Exception as e:
                   print(f"Error loading CSV: {e}")
       
       def load_from_json(self, filename: str) -> None:
           """Load data from JSON file."""
           try:
               with open(filename, 'r') as jsonfile:
                   data = json.load(jsonfile)
                   if isinstance(data, list):
                       self.data = data
                   else:
                       self.data = [data]
                   self.metadata['records_count'] = len(self.data)
                   self.metadata['source'] = filename
                   print(f"Loaded {len(self.data)} records from {filename}")
           except FileNotFoundError:
               print(f"Error: File {filename} not found")
           except Exception as e:
               print(f"Error loading JSON: {e}")
       
       def get_numeric_column_stats(self, column: str) -> Dict[str, float]:
           """Calculate statistics for a numeric column."""
           try:
               values = []
               for record in self.data:
                   if column in record and record[column]:
                       try:
                           values.append(float(record[column]))
                       except ValueError:
                           continue
               
               if not values:
                   return {'error': 'No valid numeric values found'}
               
               return {
                   'count': len(values),
                   'mean': statistics.mean(values),
                   'median': statistics.median(values),
                   'min': min(values),
                   'max': max(values),
                   'std_dev': statistics.stdev(values) if len(values) > 1 else 0
               }
           except Exception as e:
               return {'error': str(e)}
       
       def filter_data(self, column: str, value: Any) -> List[Dict]:
           """Filter data by column value."""
           return [record for record in self.data if record.get(column) == value]
       
       def get_unique_values(self, column: str) -> List[Any]:
           """Get unique values from a column."""
           values = set()
           for record in self.data:
               if column in record and record[column] is not None:
                   values.add(record[column])
           return sorted(list(values))
       
       def export_to_json(self, filename: str) -> None:
           """Export current data to JSON."""
           try:
               output = {
                   'metadata': self.metadata,
                   'data': self.data
               }
               with open(filename, 'w') as jsonfile:
                   json.dump(output, jsonfile, indent=2)
               print(f"Data exported to {filename}")
           except Exception as e:
               print(f"Error exporting to JSON: {e}")
       
       def generate_report(self) -> str:
           """Generate a summary report."""
           if not self.data:
               return "No data loaded for analysis."
           
           report = f"""
   Data Analysis Report
   ====================
   Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
   Source: {self.metadata.get('source', 'Unknown')}
   Records: {self.metadata['records_count']}
   
   Available Columns:
   {', '.join(self.data[0].keys()) if self.data else 'None'}
   
   Sample Data (first 3 records):
   """
           for i, record in enumerate(self.data[:3]):
               report += f"\n{i+1}. {record}"
           
           return report
   
   
   if __name__ == "__main__":
       # Demo functionality
       analyzer = DataAnalyzer()
       
       # Create sample data for demonstration
       sample_data = [
           {'name': 'Alice', 'age': 25, 'salary': 50000, 'department': 'Engineering'},
           {'name': 'Bob', 'age': 30, 'salary': 60000, 'department': 'Engineering'},
           {'name': 'Charlie', 'age': 35, 'salary': 70000, 'department': 'Marketing'},
           {'name': 'Diana', 'age': 28, 'salary': 55000, 'department': 'Marketing'},
           {'name': 'Eve', 'age': 32, 'salary': 65000, 'department': 'Sales'}
       ]
       
       analyzer.data = sample_data
       analyzer.metadata['records_count'] = len(sample_data)
       analyzer.metadata['source'] = 'sample_data'
       
       print(analyzer.generate_report())
       print("\nSalary Statistics:")
       print(analyzer.get_numeric_column_stats('salary'))
       print("\nDepartments:")
       print(analyzer.get_unique_values('department'))
   ```

3. **Create supporting files:**
   ```python
   # requirements.txt
   # No external dependencies for core functionality
   # Development dependencies:
   pytest>=7.0.0
   pytest-cov>=4.0.0
   flake8>=6.0.0
   black>=23.0.0
   ```

   ```python
   # config.py
   """Configuration for data analysis toolkit."""
   
   import os
   
   class Config:
       # Data processing settings
       MAX_FILE_SIZE_MB = 100
       SUPPORTED_FORMATS = ['csv', 'json']
       DEFAULT_ENCODING = 'utf-8'
       
       # Output settings
       REPORT_FORMAT = 'text'
       DECIMAL_PLACES = 2
       
       # Development settings
       DEBUG = os.environ.get('DEBUG', 'False').lower() == 'true'
       LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')
   ```

   ```python
   # tests/test_analyzer.py
   """Tests for DataAnalyzer class."""
   
   import pytest
   import json
   import tempfile
   import os
   import sys
   
   # Add parent directory to path
   sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
   
   from analyzer import DataAnalyzer
   
   class TestDataAnalyzer:
       def test_init(self):
           analyzer = DataAnalyzer()
           assert analyzer.data == []
           assert 'created' in analyzer.metadata
           assert analyzer.metadata['version'] == '1.0.0'
       
       def test_load_sample_data(self):
           analyzer = DataAnalyzer()
           sample_data = [{'name': 'Test', 'value': 100}]
           analyzer.data = sample_data
           analyzer.metadata['records_count'] = len(sample_data)
           
           assert len(analyzer.data) == 1
           assert analyzer.data[0]['name'] == 'Test'
       
       def test_numeric_stats(self):
           analyzer = DataAnalyzer()
           analyzer.data = [
               {'value': 10},
               {'value': 20},
               {'value': 30}
           ]
           
           stats = analyzer.get_numeric_column_stats('value')
           assert stats['count'] == 3
           assert stats['mean'] == 20
           assert stats['median'] == 20
           assert stats['min'] == 10
           assert stats['max'] == 30
       
       def test_filter_data(self):
           analyzer = DataAnalyzer()
           analyzer.data = [
               {'category': 'A', 'value': 1},
               {'category': 'B', 'value': 2},
               {'category': 'A', 'value': 3}
           ]
           
           filtered = analyzer.filter_data('category', 'A')
           assert len(filtered) == 2
           assert all(record['category'] == 'A' for record in filtered)
       
       def test_unique_values(self):
           analyzer = DataAnalyzer()
           analyzer.data = [
               {'category': 'A'},
               {'category': 'B'},
               {'category': 'A'},
               {'category': 'C'}
           ]
           
           unique = analyzer.get_unique_values('category')
           assert set(unique) == {'A', 'B', 'C'}
           assert len(unique) == 3
   ```

   ```bash
   # .gitignore
   __pycache__/
   *.pyc
   *.pyo
   .pytest_cache/
   .coverage
   htmlcov/
   venv/
   env/
   .env
   *.log
   temp_data/
   output/
   .DS_Store
   ```

4. **Create directory structure and initial commit:**
   ```bash
   mkdir tests
   mkdir data
   mkdir output
   
   # Create sample data file
   cat > data/sample_employees.csv << 'EOF'
   name,age,salary,department,years_experience
   Alice Johnson,25,50000,Engineering,2
   Bob Smith,30,60000,Engineering,5
   Charlie Brown,35,70000,Marketing,8
   Diana Prince,28,55000,Marketing,3
   Eve Wilson,32,65000,Sales,6
   Frank Miller,29,58000,Engineering,4
   Grace Lee,31,62000,Sales,7
   Henry Davis,27,52000,Marketing,2
   EOF
   
   git add .
   git commit -m "Initial data analysis toolkit with CSV processing and statistics"
   ```

### Step 2: Create GitHub Repository

1. **Create repository on GitHub:**
   - Go to GitHub.com
   - Click "New repository"
   - Name: `data-analysis-toolkit`
   - Description: "Python toolkit for data analysis and statistics"
   - Choose Public or Private
   - **DON'T** initialize with README (we already have local content)

2. **Note the repository URL:**
   - Copy the SSH URL: `git@github.com:yourusername/data-analysis-toolkit.git`

### Step 3: Connect Local to Remote

1. **Add remote origin:**
   ```bash
   git remote add origin git@github.com:yourusername/data-analysis-toolkit.git
   ```

2. **Verify remote configuration:**
   ```bash
   git remote -v
   # Should show:
   # origin  git@github.com:yourusername/data-analysis-toolkit.git (fetch)
   # origin  git@github.com:yourusername/data-analysis-toolkit.git (push)
   ```

3. **Push to GitHub for the first time:**
   ```bash
   git branch -M main  # Ensure main branch name
   git push -u origin main
   # -u sets upstream tracking
   ```

4. **Verify on GitHub:**
   - Refresh your GitHub repository page
   - Should see all your files and commit history

### Step 4: Practice Remote Workflows

1. **Make changes locally and push:**
   ```python
   # Add visualization capabilities to analyzer.py
   class DataVisualizer:
       """Simple text-based data visualization."""
       
       @staticmethod
       def create_histogram(values: List[float], bins: int = 10) -> str:
           """Create a simple text histogram."""
           if not values:
               return "No data to visualize"
           
           min_val, max_val = min(values), max(values)
           bin_width = (max_val - min_val) / bins
           
           # Create bins
           bin_counts = [0] * bins
           for value in values:
               bin_index = min(int((value - min_val) / bin_width), bins - 1)
               bin_counts[bin_index] += 1
           
           # Create visual representation
           max_count = max(bin_counts) if bin_counts else 1
           histogram = "Histogram:\n"
           
           for i, count in enumerate(bin_counts):
               bin_start = min_val + i * bin_width
               bin_end = min_val + (i + 1) * bin_width
               bar_length = int((count / max_count) * 40) if max_count > 0 else 0
               bar = '█' * bar_length
               histogram += f"{bin_start:6.1f}-{bin_end:6.1f}: {bar} ({count})\n"
           
           return histogram
       
       @staticmethod
       def create_bar_chart(data: Dict[str, int], max_width: int = 40) -> str:
           """Create a simple text bar chart."""
           if not data:
               return "No data to visualize"
           
           max_value = max(data.values()) if data.values() else 1
           chart = "Bar Chart:\n"
           
           for key, value in sorted(data.items()):
               bar_length = int((value / max_value) * max_width)
               bar = '█' * bar_length
               chart += f"{key:12}: {bar} ({value})\n"
           
           return chart
   
   # Add to DataAnalyzer class:
   def visualize_column_distribution(self, column: str) -> str:
       """Create visualization of column value distribution."""
       try:
           values = self.get_unique_values(column)
           if not values:
               return f"No data found for column '{column}'"
           
           # Count occurrences
           counts = {}
           for record in self.data:
               value = record.get(column)
               if value is not None:
                   counts[str(value)] = counts.get(str(value), 0) + 1
           
           return DataVisualizer.create_bar_chart(counts)
       except Exception as e:
           return f"Error creating visualization: {e}"
   
   def visualize_numeric_distribution(self, column: str) -> str:
       """Create histogram of numeric column."""
       try:
           values = []
           for record in self.data:
               if column in record and record[column]:
                   try:
                       values.append(float(record[column]))
                   except ValueError:
                       continue
           
           if not values:
               return f"No numeric data found for column '{column}'"
           
           return DataVisualizer.create_histogram(values)
       except Exception as e:
           return f"Error creating histogram: {e}"
   ```

2. **Add the visualization classes and commit:**
   ```bash
   git add analyzer.py
   git commit -m "Add text-based data visualization capabilities
   
   Features:
   - Histogram generation for numeric data
   - Bar chart creation for categorical data
   - Column distribution visualization
   - Simple ASCII-based charts for terminal use"
   
   git push origin main
   ```

3. **Add command-line interface:**
   ```python
   # cli.py
   """
   Command-line interface for data analysis toolkit.
   """
   
   import argparse
   import sys
   from analyzer import DataAnalyzer
   
   def main():
       parser = argparse.ArgumentParser(description='Data Analysis Toolkit CLI')
       parser.add_argument('file', help='Data file to analyze (CSV or JSON)')
       parser.add_argument('--format', choices=['csv', 'json'], 
                          help='File format (auto-detected if not specified)')
       parser.add_argument('--stats', help='Column to calculate statistics for')
       parser.add_argument('--filter', nargs=2, metavar=('COLUMN', 'VALUE'),
                          help='Filter data by column value')
       parser.add_argument('--unique', help='Show unique values for column')
       parser.add_argument('--visualize', help='Create visualization for column')
       parser.add_argument('--histogram', help='Create histogram for numeric column')
       parser.add_argument('--export', help='Export results to JSON file')
       parser.add_argument('--report', action='store_true', help='Generate full report')
       
       args = parser.parse_args()
       
       # Initialize analyzer
       analyzer = DataAnalyzer()
       
       # Load data
       file_format = args.format or args.file.split('.')[-1].lower()
       if file_format == 'csv':
           analyzer.load_from_csv(args.file)
       elif file_format == 'json':
           analyzer.load_from_json(args.file)
       else:
           print(f"Unsupported file format: {file_format}")
           return 1
       
       if not analyzer.data:
           print("No data loaded. Exiting.")
           return 1
       
       # Process commands
       if args.report:
           print(analyzer.generate_report())
       
       if args.stats:
           stats = analyzer.get_numeric_column_stats(args.stats)
           print(f"\nStatistics for '{args.stats}':")
           for key, value in stats.items():
               if key != 'error':
                   print(f"  {key}: {value:.2f}" if isinstance(value, float) else f"  {key}: {value}")
               else:
                   print(f"  Error: {value}")
       
       if args.filter:
           column, value = args.filter
           filtered_data = analyzer.filter_data(column, value)
           print(f"\nFiltered data ({column} = {value}): {len(filtered_data)} records")
           for record in filtered_data[:5]:  # Show first 5
               print(f"  {record}")
       
       if args.unique:
           unique_values = analyzer.get_unique_values(args.unique)
           print(f"\nUnique values in '{args.unique}':")
           for value in unique_values:
               print(f"  {value}")
       
       if args.visualize:
           chart = analyzer.visualize_column_distribution(args.visualize)
           print(f"\nDistribution of '{args.visualize}':")
           print(chart)
       
       if args.histogram:
           histogram = analyzer.visualize_numeric_distribution(args.histogram)
           print(f"\nHistogram of '{args.histogram}':")
           print(histogram)
       
       if args.export:
           analyzer.export_to_json(args.export)
       
       return 0
   
   if __name__ == "__main__":
       sys.exit(main())
   ```

4. **Commit and push CLI:**
   ```bash
   git add cli.py
   git commit -m "Add command-line interface for data analysis toolkit"
   git push origin main
   ```

### Step 5: Simulate Collaborative Development

1. **Create a "collaborator" by working in different directory:**
   ```bash
   # Simulate another developer cloning the repository
   cd ..
   git clone git@github.com:yourusername/data-analysis-toolkit.git collaborator-work
   cd collaborator-work
   ```

2. **Make changes as "collaborator":**
   ```python
   # Add data export capabilities
   # export_utils.py
   """
   Data export utilities for different formats.
   """
   
   import csv
   import json
   import xml.etree.ElementTree as ET
   from typing import List, Dict, Any
   
   class DataExporter:
       """Export data to various formats."""
       
       @staticmethod
       def to_csv(data: List[Dict], filename: str) -> None:
           """Export data to CSV format."""
           if not data:
               print("No data to export")
               return
           
           try:
               with open(filename, 'w', newline='') as csvfile:
                   fieldnames = data[0].keys()
                   writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                   writer.writeheader()
                   for row in data:
                       writer.writerow(row)
               print(f"Data exported to {filename}")
           except Exception as e:
               print(f"Error exporting to CSV: {e}")
       
       @staticmethod
       def to_json(data: List[Dict], filename: str, pretty: bool = True) -> None:
           """Export data to JSON format."""
           try:
               with open(filename, 'w') as jsonfile:
                   if pretty:
                       json.dump(data, jsonfile, indent=2)
                   else:
                       json.dump(data, jsonfile)
               print(f"Data exported to {filename}")
           except Exception as e:
               print(f"Error exporting to JSON: {e}")
       
       @staticmethod
       def to_xml(data: List[Dict], filename: str, root_name: str = "data") -> None:
           """Export data to XML format."""
           try:
               root = ET.Element(root_name)
               
               for i, record in enumerate(data):
                   record_elem = ET.SubElement(root, f"record_{i}")
                   for key, value in record.items():
                       field_elem = ET.SubElement(record_elem, key)
                       field_elem.text = str(value) if value is not None else ""
               
               tree = ET.ElementTree(root)
               tree.write(filename, encoding='utf-8', xml_declaration=True)
               print(f"Data exported to {filename}")
           except Exception as e:
               print(f"Error exporting to XML: {e}")
       
       @staticmethod
       def to_markdown_table(data: List[Dict], filename: str) -> None:
           """Export data as Markdown table."""
           if not data:
               print("No data to export")
               return
           
           try:
               with open(filename, 'w') as mdfile:
                   # Write header
                   headers = list(data[0].keys())
                   mdfile.write("| " + " | ".join(headers) + " |\n")
                   mdfile.write("| " + " | ".join(["---"] * len(headers)) + " |\n")
                   
                   # Write data rows
                   for record in data:
                       row = [str(record.get(header, "")) for header in headers]
                       mdfile.write("| " + " | ".join(row) + " |\n")
               
               print(f"Data exported to {filename}")
           except Exception as e:
               print(f"Error exporting to Markdown: {e}")
   ```

3. **Commit collaborator changes:**
   ```bash
   git add export_utils.py
   git commit -m "Add multi-format data export utilities (CSV, JSON, XML, Markdown)"
   git push origin main
   ```

### Step 6: Handle Remote Updates

1. **Return to original directory and pull updates:**
   ```bash
   cd ../data-analysis-toolkit
   
   # Check for updates
   git fetch origin
   git status
   # Should show "Your branch is behind 'origin/main'"
   
   git pull origin main
   # Should merge the collaborator's changes
   ```

2. **Make conflicting changes to test conflict resolution:**
   ```bash
   # In original directory, modify analyzer.py
   # Add a method that might conflict with remote changes
   ```

   ```python
   # Add this method to DataAnalyzer class in analyzer.py
   def export_summary(self, filename: str) -> None:
       """Export data summary to file."""
       try:
           summary = {
               'metadata': self.metadata,
               'column_stats': {},
               'summary': self.generate_report()
           }
           
           # Calculate stats for all numeric columns
           if self.data:
               for column in self.data[0].keys():
                   stats = self.get_numeric_column_stats(column)
                   if 'error' not in stats:
                       summary['column_stats'][column] = stats
           
           with open(filename, 'w') as f:
               json.dump(summary, f, indent=2)
           print(f"Summary exported to {filename}")
       except Exception as e:
           print(f"Error exporting summary: {e}")
   ```

3. **Meanwhile, collaborator makes conflicting changes:**
   ```bash
   cd ../collaborator-work
   
   # Modify the same file differently
   # Add to analyzer.py
   ```

   ```python
   # Add this DIFFERENT method to DataAnalyzer class
   def export_summary(self, filename: str, format: str = 'json') -> None:
       """Export comprehensive data summary with multiple format support."""
       try:
           from export_utils import DataExporter
           
           summary_data = [{
               'timestamp': self.metadata.get('created'),
               'source': self.metadata.get('source', 'unknown'),
               'total_records': self.metadata.get('records_count', 0),
               'columns': list(self.data[0].keys()) if self.data else [],
               'data_types': self._analyze_data_types()
           }]
           
           if format.lower() == 'csv':
               DataExporter.to_csv(summary_data, filename)
           elif format.lower() == 'xml':
               DataExporter.to_xml(summary_data, filename, 'summary')
           elif format.lower() == 'markdown':
               DataExporter.to_markdown_table(summary_data, filename)
           else:
               DataExporter.to_json(summary_data, filename)
       except Exception as e:
           print(f"Error exporting summary: {e}")
   
   def _analyze_data_types(self) -> Dict[str, str]:
       """Analyze data types for each column."""
       if not self.data:
           return {}
       
       types = {}
       for column in self.data[0].keys():
           # Simple type detection
           sample_values = [record.get(column) for record in self.data[:10]]
           sample_values = [v for v in sample_values if v is not None]
           
           if not sample_values:
               types[column] = 'unknown'
           elif all(isinstance(v, (int, float)) or 
                   (isinstance(v, str) and v.replace('.', '').replace('-', '').isdigit()) 
                   for v in sample_values):
               types[column] = 'numeric'
           else:
               types[column] = 'text'
       
       return types
   ```

4. **Push collaborator changes:**
   ```bash
   git add analyzer.py
   git commit -m "Enhance export_summary with multiple formats and data type analysis"
   git push origin main
   ```

5. **Try to push from original directory (will fail):**
   ```bash
   cd ../data-analysis-toolkit
   git add analyzer.py
   git commit -m "Add basic export_summary functionality for data analysis"
   git push origin main
   # This will fail because remote has new commits
   ```

6. **Resolve the conflict:**
   ```bash
   git fetch origin
   git pull origin main
   # This will create merge conflicts
   
   # Edit analyzer.py to resolve conflicts
   # Choose the better implementation or combine both
   # Remove conflict markers and test the resolution
   
   git add analyzer.py
   git commit -m "Resolve merge conflict: combine export_summary implementations"
   git push origin main
   ```

### Step 7: Advanced Remote Operations

1. **Work with multiple remotes:**
   ```bash
   # Add a second remote (simulate a fork scenario)
   git remote add upstream git@github.com:original-author/data-analysis-toolkit.git
   git remote -v
   # Should show both origin and upstream
   ```

2. **Practice branch management with remotes:**
   ```bash
   # Create and push a feature branch
   git checkout -b feature/data-validation
   
   # Add data validation functionality
   ```

   ```python
   # validators.py
   """
   Data validation utilities.
   """
   
   from typing import Any, List, Dict, Optional
   import re
   
   class DataValidator:
       """Validate data integrity and format."""
       
       @staticmethod
       def validate_email(email: str) -> bool:
           """Validate email format."""
           pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
           return bool(re.match(pattern, email))
       
       @staticmethod
       def validate_numeric_range(value: Any, min_val: float = None, max_val: float = None) -> bool:
           """Validate numeric value is within range."""
           try:
               num_val = float(value)
               if min_val is not None and num_val < min_val:
                   return False
               if max_val is not None and num_val > max_val:
                   return False
               return True
           except (ValueError, TypeError):
               return False
       
       @staticmethod
       def validate_required_fields(record: Dict, required_fields: List[str]) -> List[str]:
           """Check for missing required fields."""
           missing = []
           for field in required_fields:
               if field not in record or record[field] is None or record[field] == '':
                   missing.append(field)
           return missing
       
       @staticmethod
       def validate_data_consistency(data: List[Dict]) -> Dict[str, Any]:
           """Validate data consistency across records."""
           if not data:
               return {'valid': True, 'issues': []}
           
           issues = []
           
           # Check column consistency
           expected_columns = set(data[0].keys())
           for i, record in enumerate(data[1:], 1):
               record_columns = set(record.keys())
               if record_columns != expected_columns:
                   missing = expected_columns - record_columns
                   extra = record_columns - expected_columns
                   if missing:
                       issues.append(f"Record {i}: Missing columns {missing}")
                   if extra:
                       issues.append(f"Record {i}: Extra columns {extra}")
           
           # Check data type consistency
           for column in expected_columns:
               types = set()
               for record in data[:100]:  # Sample first 100 records
                   value = record.get(column)
                   if value is not None:
                       types.add(type(value).__name__)
               
               if len(types) > 2:  # Allow for some type variation
                   issues.append(f"Column '{column}': Inconsistent data types {types}")
           
           return {
               'valid': len(issues) == 0,
               'issues': issues,
               'total_records_checked': len(data)
           }
   ```

3. **Commit and push feature branch:**
   ```bash
   git add validators.py
   git commit -m "Add comprehensive data validation utilities"
   git push origin feature/data-validation
   ```

4. **Practice remote branch operations:**
   ```bash
   # List all branches including remotes
   git branch -a
   
   # Check out remote branch
   git checkout -b feature/remote-feature origin/main
   
   # Delete remote branch
   git push origin --delete feature/data-validation
   
   # Push new branch
   git push -u origin feature/remote-feature
   ```

## Verification Steps

1. **Test remote synchronization:**
   ```bash
   # Ensure both directories are synchronized
   cd ../data-analysis-toolkit
   git pull origin main
   
   cd ../collaborator-work  
   git pull origin main
   
   # Both should have identical content
   ```

2. **Verify functionality:**
   ```bash
   python analyzer.py
   python cli.py data/sample_employees.csv --report --stats salary
   ```

3. **Check remote status:**
   ```bash
   git remote -v
   git branch -a
   git log --oneline --graph --all
   ```

## Expected Results

After completing this exercise, you should have:

- ✅ Successfully connected local repository to GitHub
- ✅ Practiced pushing and pulling changes
- ✅ Experienced collaborative development workflows
- ✅ Resolved merge conflicts from remote updates
- ✅ Managed multiple remotes and feature branches
- ✅ Working data analysis toolkit with comprehensive features

## Common Issues and Solutions

### Issue: "Permission denied (publickey)"
**Solution**: Check SSH key configuration and GitHub account settings

### Issue: "Updates were rejected"
**Solution**: Pull remote changes first, resolve conflicts, then push

### Issue: "Non-fast-forward" error
**Solution**: Use `git pull` to merge remote changes before pushing

### Issue: Lost track of remote branches
**Solution**: Use `git branch -a` and `git remote show origin`

## Remote Commands Summary

| Command | Purpose |
|---------|---------|
| `git remote add origin <url>` | Connect to remote repository |
| `git push -u origin main` | Push and set upstream tracking |
| `git pull origin main` | Fetch and merge from remote |
| `git fetch origin` | Download remote changes without merging |
| `git push origin <branch>` | Push specific branch to remote |
| `git branch -a` | List all branches (local and remote) |
| `git remote -v` | Show remote repository URLs |

## Extension Challenges

1. **Multiple Remotes**: Practice working with upstream and origin
2. **Branch Protection**: Understand protected branches on GitHub
3. **SSH vs HTTPS**: Compare different authentication methods
4. **Large Files**: Handle large data files with Git LFS

## Assessment Checklist

- [ ] Can connect local repositories to GitHub
- [ ] Successfully pushes and pulls changes
- [ ] Resolves merge conflicts from remote updates
- [ ] Manages feature branches with remotes
- [ ] Understands distributed development workflows
- [ ] Can collaborate effectively using Git and GitHub
- [ ] Has working Python project with comprehensive functionality