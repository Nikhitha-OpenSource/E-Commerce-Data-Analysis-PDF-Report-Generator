# E-Commerce Data Analysis & PDF Report Generator

A comprehensive data analysis project for SuperStore sales data with automated PDF report generation.

## Project Overview

This project processes e-commerce sales data, performs exploratory data analysis (EDA), generates visualizations, and creates professional PDF reports with formatted output.

## Files & Structure

### Data Files
- **SuperStoreOrders.csv** - Raw sales data from SuperStore
- **analysis_outputs/Cleaned_SuperStoreOrders.csv** - Cleaned and processed dataset

### Python Scripts
- **pdf_report.py** - Main script to generate PDF reports
- **pdf_report_fixed.py** - Improved/fixed version of PDF report generation
- **_fpdf.py** - Custom FPDF class for enhanced PDF formatting with headers, footers, and styling

### Jupyter Notebooks
- **jupyter.ipynb** - Data loading, cleaning, and EDA analysis
- **sales.ipynb** - Sales-specific analysis and visualizations

## Key Features

### Data Processing
- Load and validate SuperStore orders dataset
- Clean sales data (handle currency formatting, remove delimiters)
- Date conversion and validation
- Remove duplicates and missing values
- Calculate derived metrics (Revenue = sales - discount)

### Visualizations
- Generate analysis plots and charts
- Export visualizations for PDF inclusion
- Store outputs in `analysis_outputs/` directory

### PDF Report Generation
- Custom PDF formatting with headers and footers
- Formatted chapter titles and sections
- Image embedding capability
- Professional styling with configurable fonts and colors

## Dependencies

```
pandas
numpy
matplotlib
fpdf
```

Install with:
```bash
pip install pandas numpy matplotlib fpdf
```

## Usage

### Data Analysis & Cleaning (Jupyter)
1. Open `jupyter.ipynb` or `sales.ipynb`
2. Run cells sequentially to load, clean, and analyze data
3. Outputs are saved to `analysis_outputs/`

### Generate PDF Report
```bash
python pdf_report.py
# or use the fixed version:
python pdf_report_fixed.py
```

## Data Dictionary

The SuperStoreOrders dataset includes:
- **order_date** - Date of the order
- **sales** - Sales amount (cleaned to float)
- **discount** - Discount applied
- **Revenue** - Calculated field (sales - discount)
- Additional order and customer details

## Output

- Cleaned dataset: `analysis_outputs/Cleaned_SuperStoreOrders.csv`
- Generated PDF reports with visualizations and analysis summaries
- Analysis plots and charts

## Notes

- Data cleaning includes handling of currency formatting and date parsing
- All processed data is exported to `analysis_outputs/` for reproducibility
- Custom PDF class allows for flexible report styling and formatting
