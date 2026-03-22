# E-Commerce Superstore Sales & Profit Analysis Dataset

**Dataset Title for Kaggle:** *Superstore Sales Analytics - Complete Business Intelligence Dataset*

## 📊 Dataset Overview

This comprehensive e-commerce superstore dataset contains detailed sales transactions, customer information, and profitability metrics across multiple regions and product categories. Ideal for exploratory data analysis, business intelligence, and predictive modeling.

### 📈 Key Statistics
- **Total Records:** 9,994 transactions
- **Time Period:** Multi-year sales data
- **Geographic Coverage:** Multiple regions and states across the country
- **Product Categories:** 3 main categories with 17 subcategories
- **Shipping Methods:** 4 different shipping modes

---

## 📋 Dataset Features

### Core Columns:
| Column | Description | Data Type |
|--------|-------------|-----------|
| Order ID | Unique identifier for each order | String |
| Ship Mode | Shipping method (Standard, Second Class, First Class, Same Day) | Categorical |
| Segment | Customer segment (Consumer, Corporate, Home Office) | Categorical |
| Country | Country of transaction | String |
| City | City of delivery | String |
| State | State of delivery | String |
| Region | Geographic region (East, West, South, Central) | Categorical |
| Category | Product category (Furniture, Office Supplies, Technology) | Categorical |
| Sub-Category | Specific product type (17 different subcategories) | Categorical |
| Sales | Revenue generated from the transaction | Numerical (Float) |
| Quantity | Number of units sold | Integer |
| Discount | Discount percentage applied | Numerical (Float) |
| Profit | Net profit from the transaction | Numerical (Float) |

---

## 🎯 Use Cases & Applications

✅ **Exploratory Data Analysis (EDA)**
- Identify sales trends and patterns
- Discover regional performance variations
- Analyze product category profitability

✅ **Business Intelligence**
- Regional sales performance dashboards
- Discount impact analysis on profitability
- Shipping method optimization
- Customer segment analysis

✅ **Predictive Modeling**
- Sales forecasting
- Profit prediction
- Customer segmentation classification
- Discount optimization models

✅ **Statistical Analysis**
- Correlation analysis between features
- Distribution analysis of sales metrics
- Profitability patterns by region/category

---

## 📁 Dataset Contents

```
e_commerce_project/
├── Sample_Superstore.xlsx          # Main dataset (Excel format)
├── requirements.txt                 # Python dependencies
├── readme.md                        # This file
└── scripts/
    └── 01_data_analysis.ipynb      # Complete analysis notebook
```

---

## 🛠️ Technical Setup & Requirements

### Prerequisites
- **Python Version:** 3.8 or higher
- **Environment:** Jupyter Notebook or JupyterLab

### Installation Steps

```bash
# 1. Clone or download the repository
cd e_commerce_project

# 2. Create a Python virtual environment
python -m venv .venv

# 3. Activate the environment
# On Windows (Command Prompt):
.venv\Scripts\activate

# On Windows (Git Bash):
source .venv/bin/activate

# On macOS/Linux:
source .venv/bin/activate

# 4. Install required packages
pip install -r requirements.txt
```

### Required Libraries
- **pandas** (>=1.5.0) - Data manipulation and analysis
- **numpy** (>=1.23.0) - Numerical computing
- **matplotlib** (>=3.6.0) - Static data visualization
- **seaborn** (>=0.12.0) - Statistical data visualization
- **plotly** (>=5.0.0) - Interactive visualizations
- **scipy** (>=1.10.0) - Statistical computations
- **openpyxl** (>=3.10.0) - Excel file handling
- **ipykernel** (>=6.0.0) - Jupyter kernel support

---

## 📊 Analysis Included in Notebook

The companion Jupyter notebook (`01_data_analysis.ipynb`) includes:

1. **Data Loading & Exploration**
   - Dataset shape and structure
   - Data types and null value analysis
   - Duplicate detection

2. **Correlation Analysis**
   - Heatmap visualization of numerical correlations
   - Feature relationships

3. **Distribution Analysis**
   - Histogram and ECDF plots for numerical columns
   - Count plots for categorical variables
   - Violin plots for profit distribution by state

4. **Category Analysis**
   - Sub-category wise sales and discount breakdown
   - Category profit and quantity pie charts

5. **Geographic Analysis**
   - Regional sales and profit aggregation
   - State-wise profit distribution
   - City-wise sales patterns

6. **Shipping & Segmentation Analysis**
   - Ship mode distribution
   - Segment analysis
   - Multi-variable relationships (pair plots)

7. **Advanced Visualizations**
   - Scatter plots with multiple dimensions
   - KDE (Kernel Density Estimation) plots
   - Interactive multi-variable analysis

---

## 🚀 Quick Start Guide

### Loading the Dataset

```python
import pandas as pd

# Load the dataset
df = pd.read_excel('Sample_Superstore.xlsx')

# Display basic information
print(df.head())
print(df.info())
print(df.describe())
```

### Running the Analysis Notebook

```bash
# Start Jupyter Notebook
jupyter notebook scripts/01_data_analysis.ipynb

# Or use JupyterLab
jupyter lab scripts/01_data_analysis.ipynb
```

---

## 📈 Key Insights & Findings

The analysis reveals:
- **Regional Performance:** Varying profit margins across regions
- **Category Trends:** Technology products show different profit patterns compared to Furniture
- **Discount Impact:** Correlation patterns between discount and profitability
- **Shipping Efficiency:** Different shipping modes affect delivery costs and customer satisfaction
- **Geographic Hotspots:** Certain cities and states drive higher sales volumes

---

## 💡 Recommendations for Analysis

1. **Data Cleaning:** Check for outliers, especially negative profits
2. **Feature Engineering:** Create derived features (profit margin %, discount brackets)
3. **Segmentation:** Apply clustering on sales metrics
4. **Time Series:** If date columns are available, conduct temporal analysis
5. **Prediction:** Build regression models for sales/profit forecasting

---

## 📝 Code Example - Basic Analysis

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_excel('Sample_Superstore.xlsx')

# Sales by Region
regional_sales = df.groupby('Region')[['Sales', 'Profit']].sum()
print(regional_sales)

# Visualization
plt.figure(figsize=(10, 6))
sns.barplot(data=df, x='Region', y='Sales', palette='viridis')
plt.title('Sales by Region')
plt.show()

# Correlation analysis
correlation = df[['Sales', 'Discount', 'Profit', 'Quantity']].corr()
print(correlation)
```

---

## 📊 Dataset Statistics Summary

- **Missing Values:** Check with `df.isnull().sum()`
- **Duplicates:** Verify with `df.duplicated().sum()`
- **Numerical Summary:** Available via `df.describe()`
- **Data Types:** Mixed (numerical, categorical, datetime)

---

## ⚙️ Troubleshooting

### Excel File Won't Load
```python
# Ensure openpyxl is installed
pip install openpyxl

# Verify the file path
df = pd.read_excel('Sample_Superstore.xlsx', sheet_name=0)
```

### Visualization Not Displaying in Notebook
```python
# Add at the beginning of notebook
%matplotlib inline
%config InlineBackend.figure_format = 'retina'
```

### Memory Issues with Large Datasets
```python
# Read specific columns only
df = pd.read_excel('Sample_Superstore.xlsx', usecols=['Sales', 'Profit', 'Region'])
```

---

## 📚 Learning Resources

- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Guides](https://matplotlib.org/stable/contents.html)
- [Seaborn Tutorials](https://seaborn.pydata.org/tutorial.html)
- [Plotly Documentation](https://plotly.com/python/)

---

## � Data Source & Attribution

**Dataset Name:** Sample Superstore Sales Dataset

**Source:** Public Educational Dataset (Educational Commons)

**Original Usage:** Widely used in business analytics, BI tools training, and data science education

**Data Type:** Fictional but realistic educational dataset

**License:** CC0 1.0 Universal (Public Domain)
- ✓ Free to use, modify, and redistribute
- ✓ No attribution required (but appreciated)
- ✓ Commercial use permitted

**Important Note:** This is a fictional superstore dataset created for educational purposes. It contains realistic but simulated business patterns and should not be used for real-world business decisions.

**For Complete Source Information:** See [DATA_SOURCE.md](DATA_SOURCE.md)

---

## �👤 Author

**Name:** Rehana  
**Email:** rehr5210@gmail.com  
**LinkedIn:** [Profile](https://www.linkedin.com/in/rehana-rehana-9a37782b9/)

---

## 📄 License

This dataset and analysis are provided for educational and business intelligence purposes.

---

## 🤝 Contributing

Found insights or improvements? Feel free to:
- Share additional analyses
- Report data quality issues
- Suggest new visualizations
- Add new analysis sections

---

## ❓ FAQ

**Q: Can I use this dataset commercially?**  
A: Check your local terms and Kaggle's dataset license specifications.

**Q: How often is this dataset updated?**  
A: Dataset version and update frequency depends on source. Check the Kaggle dataset page.

**Q: Are there any known data quality issues?**  
A: Run the data quality checks in the notebook to identify outliers and anomalies.

**Q: Can I modify and republish this dataset?**  
A: Follow Kaggle's attribution and licensing guidelines.

---

## 📞 Support

For questions or issues:
- Review the Jupyter notebook examples
- Check the troubleshooting section above
- Refer to library documentation links provided

---

**Last Updated:** March 2026  
**Dataset Version:** 1.0
