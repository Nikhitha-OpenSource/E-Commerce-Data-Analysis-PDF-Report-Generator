from fpdf import FPDF
import os

class PDFReport(FPDF):
    """
    A custom FPDF class for generating an E-Commerce Data Analysis Report.
    Includes custom headers, footers, chapter titles, body text, and image handling.
    """
    # --- Constants for better maintainability and readability ---
    HEADER_FONT_SIZE = 16
    FOOTER_FONT_SIZE = 8
    CHAPTER_TITLE_FONT_SIZE = 14
    CHAPTER_BODY_FONT_SIZE = 12
    PLOT_TITLE_FONT_SIZE = 12 # Specific font size for plot titles

    DEFAULT_CELL_HEIGHT = 10
    CHAPTER_BODY_LINE_HEIGHT = 8
    AUTO_PAGE_BREAK_MARGIN = 15

    CHAPTER_TITLE_FILL_COLOR = (200, 220, 255)
    IMAGE_WIDTH = 180
    IMAGE_X_POS = 15
    IMAGE_SPACING_AFTER = 5 # Vertical space after an image

    def __init__(self, orientation='P', unit='mm', format='A4'):
        """
        Initializes the PDFReport instance.
        Sets up the default output directory for images.
        """
        super().__init__(orientation, unit, format)
        self.output_dir = 'analysis_outputs' # Default directory for plots

    def header(self):
        """Page header for the PDF report."""
        # Arial bold 15
        self.set_font('Times New Roman', 'B', 16)
        self.set_font('Arial', 'B', self.HEADER_FONT_SIZE)
        # Title
        self.cell(0, 10, 'E-Commerce Data Analysis Report', 0, 1, 'C')
        self.cell(0, self.DEFAULT_CELL_HEIGHT, 'E-Commerce Data Analysis Report', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        """Page footer for the PDF report, including page number."""
        # Position at 1.5 cm from bottom
        self.set_y(-15)
        self.set_y(-self.AUTO_PAGE_BREAK_MARGIN)
        # Arial italic 8
        self.set_font('Times New Roman', 'I', 8)
        self.set_font('Arial', 'I', self.FOOTER_FONT_SIZE)
        # Page number
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')
        self.cell(0, self.DEFAULT_CELL_HEIGHT, f'Page {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        """Adds a formatted chapter title to the PDF."""
        # Arial 12
        self.set_font('Arial', 'B', 14)
        self.set_font('Arial', 'B', self.CHAPTER_TITLE_FONT_SIZE)
        # Background color
        self.set_fill_color(200, 220, 255)
        self.set_fill_color(*self.CHAPTER_TITLE_FILL_COLOR)
        # Title
        self.cell(0, 10, title, 0, 1, 'L', 1)
        self.cell(0, self.DEFAULT_CELL_HEIGHT, title, 0, 1, 'L', 1)
        self.ln(4)

    def chapter_body(self, text):
        """Adds formatted body text to the PDF."""
        # Times 12
        self.set_font('Times', '', 12)
        self.set_font('Times', '', self.CHAPTER_BODY_FONT_SIZE)
        # Output justified text
        self.multi_cell(0, 8, text)
        self.multi_cell(0, self.CHAPTER_BODY_LINE_HEIGHT, text)
        self.ln()

    def add_plot(self, filename, title):
        """
        Helper method to add an image (plot) to the PDF if it exists.
        Includes a title above the image.
        """
        filepath = os.path.join(self.output_dir, filename)
        if os.path.exists(filepath):
            self.set_font('Arial', 'B', self.PLOT_TITLE_FONT_SIZE)
            self.cell(0, self.DEFAULT_CELL_HEIGHT, title, 0, 1, 'C')
            self.image(filepath, x=self.IMAGE_X_POS, w=self.IMAGE_WIDTH)
            self.ln(self.IMAGE_SPACING_AFTER)
        else:
            self.set_font('Arial', '', self.PLOT_TITLE_FONT_SIZE - 2) # Slightly smaller for error
            self.set_text_color(255, 0, 0) # Red color for error message
            self.cell(0, self.DEFAULT_CELL_HEIGHT, f'[Image not found: {filename}]', 0, 1, 'C')
            self.set_text_color(0, 0, 0) # Reset text color to black
            self.ln(self.IMAGE_SPACING_AFTER)

# Initialize PDF
pdf = PDFReport()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.set_auto_page_break(auto=True, margin=pdf.AUTO_PAGE_BREAK_MARGIN)

# --- PAGE 1: Executive Summary & Business Insights ---
pdf.add_page()
pdf.chapter_title('Executive Summary & Business Insights')

insights_text = """Based on the comprehensive analysis of the Superstore dataset, including descriptive statistics, probability modeling, and visual trends, we have identified several key insights regarding customer purchasing behavior, sales trends, and risk patterns.

1. Which region performs best?
North Asia and Central Asia are the top-performing regions in terms of average sales, yielding over $370 in average sales per transaction. Oceania and Southeast Asia follow closely behind.

2. Which category is most risky?
Furniture is undeniably the most risky category. It exhibits a high standard deviation in profit (approx. $190), and roughly 31.6% of all furniture orders result in a negative profit. This indicates high volatility and frequent losses.

3. Is the discount strategy profitable?
No, the current discount strategy is actively harming profitability. There is a strong negative correlation (-0.32) between discounts and profit. Conditional probability analysis reveals that when a discount greater than 20% is applied, the transaction results in a loss almost 90% of the time.

4. Are sales normally distributed?
No. Both visual histograms and statistical kurtosis/skewness indicate that sales are highly right-skewed. The vast majority of orders are small-to-medium in value, with a few massive outlier transactions pulling the mean significantly higher than the median.

5. Strategic Recommendations for Management:
• Implement a Discount Cap: Strictly cap all routine discounts at 20% to immediately halt the massive profit hemorrhaging seen in highly discounted orders.
• Restructure Furniture Pricing: Conduct a deep dive into the supply chain and pricing model for the Furniture category. Consider raising base prices or reducing shipping subsidies to offset the 31% loss rate.
• Capitalize on Asian Markets: Investigate the operational successes in the North and Central Asia regions and attempt to replicate these strategies in lower-performing regions like EMEA and Africa."""

pdf.chapter_body(insights_text)

# --- PAGE 2: Sales Trends & Regional Performance ---
pdf.add_page()
pdf.chapter_title('Sales Trends & Regional Performance')
 # The output_dir is now an attribute of the pdf object
 # The add_plot function has been moved into the PDFReport class as a method.

output_dir = 'analysis_outputs'
pdf.add_plot('1_monthly_sales_trend.png', 'Figure 1: Monthly Sales Trend (2011-2014)')
pdf.add_plot('2_sales_by_region.png', 'Figure 2: Average Sales by Region')

# Helper function to add image if it exists
def add_plot(pdf_obj, filename, title, y_offset=0):
    filepath = os.path.join(output_dir, filename)
    if os.path.exists(filepath):
        pdf_obj.set_font('Arial', 'B', 12)
        pdf_obj.cell(0, 10, title, 0, 1, 'C')
        # Insert image (centered)
        pdf_obj.image(filepath, x=15, w=180)
        pdf_obj.ln(5)
    else:
        pdf_obj.cell(0, 10, f'[Image not found: {filename}]', 0, 1)

add_plot(pdf, '1_monthly_sales_trend.png', 'Figure 1: Monthly Sales Trend (2011-2014)')
add_plot(pdf, '2_sales_by_region.png', 'Figure 2: Average Sales by Region')

# --- PAGE 3: Category Risk & Distributions ---
pdf.add_page()
pdf.chapter_title('Category Risk & Distribution Analysis')

add_plot(pdf, '3_profit_by_category.png', 'Figure 3: Average Profit by Category')
add_plot(pdf, '6_sales_boxplot.png', 'Figure 4: Sales Spread & Outliers by Category')
pdf.add_plot('3_profit_by_category.png', 'Figure 3: Average Profit by Category')
pdf.add_plot('6_sales_boxplot.png', 'Figure 4: Sales Spread & Outliers by Category')

# --- PAGE 4: Correlation & Law of Large Numbers ---
pdf.add_page()
pdf.chapter_title('Correlation & Statistical Simulations')

add_plot(pdf, '8_discount_vs_profit.png', 'Figure 5: The Negative Impact of Discounts on Profit')
add_plot(pdf, '9_lln_convergence.png', 'Figure 6: Law of Large Numbers (Profit Convergence)')
pdf.add_plot('8_discount_vs_profit.png', 'Figure 5: The Negative Impact of Discounts on Profit')
pdf.add_plot('9_lln_convergence.png', 'Figure 6: Law of Large Numbers (Profit Convergence)')

# Save the PDF
pdf_filename = "Final_Ecommerce_Analysis_Report.pdf"
pdf.output(pdf_filename)
print(f"Success! PDF report generated and saved as '{pdf_filename}'")