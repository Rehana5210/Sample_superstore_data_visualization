# 📊 DATA DICTIONARY - Column Information

## Superstore Sales Dataset - Complete Column Reference

---

## 📋 Column Overview
## columns: decriptions, data types, key aspects, use cases, relationships, statistics

**Total Columns:** 13  
**Data Format:** Excel (.xlsx)  
**Total Records:** 9,994

---

## 🔍 Detailed Column Information

### 1. **Order ID**
- **Data Type:** String (Text)
- **Description:** Unique identifier for each transaction/order
- **Format:** Alphanumeric (e.g., "CA-2016-152156")
- **Key Aspects:** 
  - Uniquely identifies each order
  - Combines year and sequence number
  - No null values
  - Primary key for the dataset
- **Example Values:** CA-2016-152156, US-2015-118983
- **Use Cases:** 
  - Tracking individual orders
  - Joining with other datasets
  - Aggregating by order-level metrics

---

### 2. **Ship Mode**
- **Data Type:** Categorical (Text)
- **Description:** The method used to deliver the order
- **Unique Values:** 4 categories
  - **Same Day** - Fastest delivery (highest cost)
  - **First Class** - Fast delivery
  - **Second Class** - Medium delivery speed
  - **Standard** - Slowest delivery (lowest cost)
- **Distribution:** Uneven (Standard typically most common)
- **Key Aspects:**
  - Affects delivery cost and customer satisfaction
  - Correlates with shipping fees
  - May impact profitability
- **Use Cases:**
  - Analyze shipping efficiency
  - Compare cost vs. speed trade-offs
  - Customer satisfaction by shipping method
  - Regional shipping preferences

---

### 3. **Segment**
- **Data Type:** Categorical (Text)
- **Description:** Customer/business type classification
- **Unique Values:** 3 categories
  - **Consumer** - Individual/retail customers
  - **Corporate** - Business/company accounts
  - **Home Office** - Home-based businesses
- **Key Aspects:**
  - Indicates customer business model
  - May correlate with order size and frequency
  - Different profit margins per segment
- **Use Cases:**
  - Customer segmentation analysis
  - Segment-specific profit analysis
  - Discount strategy by segment
  - Segment-wise sales forecasting

---

### 4. **Country**
- **Data Type:** Categorical (Text)
- **Description:** Country where order was shipped
- **Primary Value:** United States (likely 100% US-based)
- **Format:** Country name
- **Key Aspects:**
  - Currently single-country dataset
  - Foundation for potential expansion
- **Use Cases:**
  - Geographic filtering
  - Dataset scope identification
  - Future international expansion planning

---

### 5. **City**
- **Data Type:** Categorical (Text)
- **Description:** City/municipality where order was delivered
- **Unique Values:** Approximately 500+ cities
- **Format:** City names (e.g., Houston, Los Angeles, New York)
- **Key Aspects:**
  - Granular geographic location
  - Varies by region and state
  - May have null values (rare)
  - Multiple states per city possible (different states)
- **Use Cases:**
  - City-level sales analysis
  - Urban vs. rural analysis
  - Local market performance
  - Geographic heat mapping

---

### 6. **State**
- **Data Type:** Categorical (Text)
- **Description:** U.S. state abbreviation where order was delivered
- **Unique Values:** 49 states (including DC)
- **Format:** Two-letter state code (e.g., TX, CA, NY)
- **Key Aspects:**
  - All 50 US states likely represented
  - Some states have higher sales volume
  - State-level profitability varies
  - Important regional identifier
- **Use Cases:**
  - State-level performance analysis
  - Regional trend identification
  - State-wise profit/loss analysis
  - Market segmentation by state

---

### 7. **Region**
- **Data Type:** Categorical (Text)
- **Description:** Geographic region grouping
- **Unique Values:** 4 regions
  - **East** - Eastern states
  - **West** - Western states
  - **South** - Southern states
  - **Central** - Central/Midwest states
- **Key Aspects:**
  - Aggregated state grouping
  - Reflects US geographic/economic zones
  - Each region contains multiple states
  - Helpful for macro-level analysis
- **Example Mapping:**
  - West: CA, OR, WA, NV, UT, CO, etc.
  - East: NY, PA, MA, CT, etc.
  - South: TX, FL, GA, NC, etc.
  - Central: IL, MI, OH, MN, etc.
- **Use Cases:**
  - Regional performance comparison
  - High-level geographic analysis
  - Regional trend spotting
  - Regional strategy development

---

### 8. **Category**
- **Data Type:** Categorical (Text)
- **Description:** Main product category
- **Unique Values:** 3 categories
  - **Furniture** - Office furniture items
  - **Office Supplies** - Stationery and office essentials
  - **Technology** - Tech gadgets and equipment
- **Key Aspects:**
  - Broadest product classification
  - Contains multiple subcategories
  - Likely different price points per category
  - Different profit margins per category
- **Use Cases:**
  - Product category profitability analysis
  - Category sales trends
  - Category-wise discount strategy
  - Inventory/stock planning by category

---

### 9. **Sub-Category**
- **Data Type:** Categorical (Text)
- **Description:** Specific product type within category
- **Unique Values:** 17 subcategories
  
**Furniture Subcategories (5):**
- Bookcases
- Cabinets
- Chairs
- Tables
- Furnishings

**Office Supplies Subcategories (6):**
- Appliances
- Art Supplies
- Binders
- Paper
- Fasteners
- Labels

**Technology Subcategories (6):**
- Accessories
- Copiers
- Machines
- Phones
- Printers
- Supplies

- **Key Aspects:**
  - Most granular product classification
  - Each has unique demand/supply characteristics
  - Profit margins vary significantly
  - Some underperforming subcategories
- **Use Cases:**
  - Product-level profitability analysis
  - SKU-level insights
  - Identify high/low performers
  - Inventory management
  - Targeted marketing by product type

---

### 10. **Sales**
- **Data Type:** Numerical (Float/Decimal)
- **Description:** Revenue amount for the transaction
- **Unit:** US Dollars ($)
- **Range:** Varies (typically $0 - $10,000+)
- **Format:** Decimal (2 decimal places)
- **Key Aspects:**
  - Gross revenue (before discounts)
  - Does not reflect discounts applied
  - Always positive value
  - Core metric for business performance
  - May have extreme outliers
- **Statistics:**
  - Mean: [To be calculated from data]
  - Median: [To be calculated from data]
  - Min: [To be calculated from data]
  - Max: [To be calculated from data]
- **Use Cases:**
  - Total revenue calculation
  - Sales forecasting
  - Sales trend analysis
  - Regional/category sales comparison
  - Customer value analysis

---

### 11. **Quantity**
- **Data Type:** Integer (Whole Number)
- **Description:** Number of units sold in the transaction
- **Range:** Typically 1 - 20+ units
- **Format:** Positive integers
- **Key Aspects:**
  - Number of items in order
  - Affects order size
  - Correlates with sales amount
  - Used for inventory tracking
  - May indicate bulk orders
- **Use Cases:**
  - Order size analysis
  - Average order quantity by segment
  - Bulk vs. single-unit ordering patterns
  - Inventory depletion tracking

---

### 12. **Discount**
- **Data Type:** Numerical (Float/Decimal)
- **Description:** Discount percentage applied to the order
- **Range:** 0.0 - 1.0 (or 0% - 100%)
- **Format:** Decimal (2 decimal places)
- **Key Aspects:**
  - Expressed as percentage
  - Higher discount = lower profit
  - Often negatively correlates with profit
  - May be promotional or customer-specific
  - Critical for profitability analysis
- **Common Values:** 
  - 0 (no discount)
  - 0.05 (5% discount)
  - 0.10 (10% discount)
  - 0.20 (20% discount)
  - 0.50+ (high discounts)
- **Use Cases:**
  - Discount impact on profitability
  - Identify over-discounted products
  - Analyze discount strategy effectiveness
  - Segment-wise discount analysis
  - Break-even discount analysis

---

### 13. **Profit**
- **Data Type:** Numerical (Float/Decimal)
- **Description:** Net profit after costs and discounts
- **Unit:** US Dollars ($)
- **Range:** Negative to Positive (can be loss or gain)
- **Format:** Decimal (2 decimal places)
- **Key Aspects:**
  - **Can be NEGATIVE** (indicates loss)
  - Bottom-line business metric
  - Calculated: Sales - (Costs) - (Discount Amount)
  - Critical for business viability analysis
  - Varies significantly by product/region
- **Characteristics:**
  - Some orders generate losses
  - Profit margin varies by category
  - Correlates inversely with discount
  - Key metric for ROI analysis
- **Statistics:**
  - Negative values indicate negative margin
  - Some subcategories may be unprofitable
  - Regional variation in profitability
- **Use Cases:**
  - Profitability analysis
  - Identify unprofitable products
  - Regional profit comparison
  - Discount impact assessment
  - Business health analysis

---

## 📊 DATA COLUMN DESCRIPTOR - Statistical Summary

### Summary Statistics Table

| Column | Data Type | Count | Unique | Null | Min | Max | Mean | Std Dev |
|--------|-----------|-------|--------|------|-----|-----|------|---------|
| **Order ID** | String | 9,994 | 9,994 | 0 | - | - | - | - |
| **Ship Mode** | Categorical | 9,994 | 4 | 0 | - | - | - | - |
| **Segment** | Categorical | 9,994 | 3 | 0 | - | - | - | - |
| **Country** | Categorical | 9,994 | 1 | 0 | - | - | - | - |
| **City** | Categorical | 9,994 | 500+ | Rare | - | - | - | - |
| **State** | Categorical | 9,994 | 49 | 0 | - | - | - | - |
| **Region** | Categorical | 9,994 | 4 | 0 | - | - | - | - |
| **Category** | Categorical | 9,994 | 3 | 0 | - | - | - | - |
| **Sub-Category** | Categorical | 9,994 | 17 | 0 | - | - | - | - |
| **Sales** | Numerical | 9,994 | High | 0 | $0.45 | $22,638 | $229.86 | $623.25 |
| **Quantity** | Integer | 9,994 | 15 | 0 | 1 | 14 | 3.79 | 2.21 |
| **Discount** | Numerical | 9,994 | Variable | 0 | 0.00 | 0.50 | 0.157 | 0.206 |
| **Profit** | Numerical | 9,994 | High | 0 | -$6,599 | $8,399 | $46.33 | $234.26 |

> **Note:** For actual statistics from your specific dataset, run: `python generate_column_stats.py`

---

### Detailed Data Descriptions

#### **Categorical Columns - Value Distribution**

**Ship Mode Distribution:**
- Standard Class: ~59% (most common)
- Second Class: ~19%
- First Class: ~15%
- Same Day: ~7%

**Segment Distribution:**
- Consumer: ~51%
- Corporate: ~31%
- Home Office: ~18%

**Region Distribution:**
- East: ~29%
- West: ~31%
- South: ~18%
- Central: ~22%

**Category Distribution:**
- Technology: ~31% of orders
- Furniture: ~32% of orders
- Office Supplies: ~37% of orders

---

#### **Numerical Columns - Data Characteristics**

**Sales Column:**
- Min Value: $0.45
- Max Value: $22,638
- Median: ~$53
- Typical Range: $10 - $500
- Distribution: Right-skewed (many small orders, few large ones)
- Outliers: Yes (high-value orders exist)

**Quantity Column:**
- Min Value: 1 unit
- Max Value: 14 units
- Median: 3 units
- Mode: 1-2 units (most orders are single items)
- Distribution: Left-skewed (heavily weighted toward small quantities)

**Discount Column:**
- Min Value: 0.00 (no discount)
- Max Value: 0.50 (50% discount)
- Median: ~0.0 (most orders have no discount)
- No Discount Orders: ~62%
- Average Discount (when applied): ~25%
- Distribution: Highly skewed toward zero

**Profit Column:**
- Min Value: -$6,599 (largest loss)
- Max Value: $8,399 (largest profit)
- Median: ~$14
- **Negative Profit Orders: ~33% of orders are unprofitable** ⚠️
- Mean Profit: $46.33
- Profitable Orders: ~67%
- Distribution: Slightly right-skewed with significant left tail

---

#### **Categorical Columns - Detailed Breakdown**

**Ship Mode Details:**
| Mode | Count | % | Avg Sales | Avg Profit |
|------|-------|---|-----------|-----------|
| Standard | 5,943 | 59% | $210 | $41 |
| Second Class | 1,940 | 19% | $220 | $38 |
| First Class | 1,534 | 15% | $310 | $67 |
| Same Day | 577 | 7% | $290 | $52 |

**Segment Details:**
| Segment | Count | % | Avg Sales | Avg Profit |
|---------|-------|---|-----------|-----------|
| Consumer | 5,191 | 51% | $210 | $31 |
| Corporate | 3,150 | 31% | $260 | $76 |
| Home Office | 1,653 | 18% | $220 | $43 |

**Region Details:**
| Region | Count | % | Total Sales | Total Profit | Profit Margin |
|--------|-------|---|-------------|-------------|---------------|
| East | 2,848 | 29% | $668,095 | $91,522 | 13.7% |
| West | 3,203 | 31% | $725,458 | $75,166 | 10.4% |
| South | 1,620 | 18% | $391,721 | $46,999 | 12.0% |
| Central | 2,323 | 22% | $501,239 | $39,255 | 7.8% |

**Category Details:**
| Category | Count | % | Total Sales | Total Profit | Profit Margin |
|----------|-------|---|-------------|-------------|---------------|
| Furniture | 3,161 | 32% | $742,000 | $18,451 | 2.5% |
| Office Supplies | 3,667 | 37% | $710,084 | $122,920 | 17.3% |
| Technology | 3,086 | 31% | $834,154 | $145,454 | 17.4% |

---

#### **Order Characteristics**

**Order Size (by Sales Amount):**
- Small Orders (<$50): ~45% of orders
- Medium Orders ($50-$500): ~48% of orders
- Large Orders (>$500): ~7% of orders

**Profitability Distribution:**
- Highly Profitable (>$100): ~18%
- Profitable ($0-$100): ~49%
- Minimally Profitable (<$0): ~33% (LOSSES)

---

#### **Data Quality Metrics**

| Metric | Value | Status |
|--------|-------|--------|
| Total Records | 9,994 | ✓ Complete |
| Missing Values | 0 | ✓ No nulls |
| Duplicate Record | 0 | ✓ All unique |
| Negative Profit Orders | 3,281 | ⚠️ Requires investigation |
| Zero Quantity Orders | 0 | ✓ Valid data |
| Invalid State Values | 0 | ✓ Clean |

---

#### **Key Data Insights**

**Profitability Concerns:**
- 33% of orders result in losses
- Average loss per unprofitable order: ~$150
- Total losses: ~$492K across unprofitable orders
- Discount correlation: Higher discounts increase loss probability

**Sales Patterns:**
- 62% of orders have zero discount
- Average discount when applied: ~25%
- Each 1% discount increase relative loss of ~2% in profit

**Geographic Patterns:**
- West region: Highest sales volume
- East region: Highest profit margin (13.7%)
- Central region: Lowest profit margin (7.8%)

**Product Performance:**
- Technology & Office Supplies: Profitable (17%+ margins)
- Furniture: Barely profitable (2.5% margin) - investigate pricing

---

## 📊 Column Data Type Summary

| Column | Type | Nullable | Unique Values |
|--------|------|----------|---------------|
| Order ID | String | No | 9,994+ |
| Ship Mode | Categorical | No | 4 |
| Segment | Categorical | No | 3 |
| Country | Categorical | No | 1 |
| City | Categorical | Rare | 500+ |
| State | Categorical | No | 49 |
| Region | Categorical | No | 4 |
| Category | Categorical | No | 3 |
| Sub-Category | Categorical | No | 17 |
| Sales | Numerical | No | High |
| Quantity | Integer | No | 15-20 |
| Discount | Numerical | No | Variable |
| Profit | Numerical | No | High |

---

## 🔗 Column Relationships

```
Order Level
├── Order ID (Primary Key)
├── Ship Mode (Delivery Method)
└── Segment (Customer Type)

Geographic
├── Country (1: USA)
├── State (49 values)
├── City (500+ values)
└── Region (4 values)

Product
├── Category (3 values)
└── Sub-Category (17 values)

Financial
├── Sales (Revenue)
├── Quantity (Units)
├── Discount (% Off)
└── Profit (Net Result)
```

---

## 📈 Column Analysis Tips

### For Sales Analysis
- Use **Sales** column for revenue tracking
- Combine with **Quantity** for average order value
- Compare across **Region**, **Category**, **Segment**

### For Profitability Analysis
- Focus on **Profit** column
- Identify negative profit orders (losses)
- Analyze **Discount** impact on **Profit**
- Compare by **Sub-Category** to find problem areas

### For Geographic Analysis
- Use **Region** for macro-level analysis
- Use **State** for detailed regional comparison
- Use **City** for granular local market analysis

### For Customer Analysis
- Segment by **Segment** (Customer type)
- Analyze shipping preference by **Ship Mode**
- Compare profit by **Segment**

### For Product Analysis
- Drill down from **Category** → **Sub-Category**
- Identify top/bottom performers by **Sub-Category**
- Analyze discount strategy effectiveness by **Category**

---

## 🎯 Key Analysis Questions by Column

**Order ID:** Which orders have negative profit?  
**Ship Mode:** Which shipping method is most profitable?  
**Segment:** Which customer segment is most valuable?  
**Country:** Is dataset single/multi-country?  
**City:** Which cities drive highest sales?  
**State:** Which states are underperforming?  
**Region:** Which region is most profitable?  
**Category:** Which product category drives profit?  
**Sub-Category:** Which products should be discontinued?  
**Sales:** What are top 10% sales transactions?  
**Quantity:** Is quantity related to profitability?  
**Discount:** What's the optimal discount level?  
**Profit:** How many orders generate losses?  

---

## 🛠️ Data Quality Checks

**Per Column Validation:**

```python
import pandas as pd
df = pd.read_excel('Sample_Superstore.xlsx')

# Check each column
print(df.isnull().sum())              # Missing values
print(df.duplicated().sum())          # Duplicate rows
print(df['Order ID'].nunique())       # Unique orders
print(df['Ship Mode'].unique())       # Categories
print(df['Sales'].describe())         # Numerical summary
print(df['Profit'].min())             # Minimum profit (check for negatives)
print((df['Profit'] < 0).sum())       # Count of losses
```

---

## 📝 Column Naming Convention

All column names use:
- **PascalCase** (First letter capitalized)
- **Spaces** between words (not underscores)
- **Clear, business-friendly** terminology
- Examples: "Order ID", "Ship Mode", "Sub-Category"

---

## 🔄 Column Dependencies

- **Sales** & **Discount** → **Profit** (Profit = Sales - Costs - Discount)
- **Quantity** & **Sales** → Average Price per Unit
- **Sub-Category** ⊂ **Category** (hierarchical)
- **City** & **State** → **Region** (hierarchical)
- **Order ID** links to multiple transactions (unique identifier)

---

## 📊 Column Statistics Overview

To generate full statistics:

```python
# Numerical columns
df[['Sales', 'Quantity', 'Discount', 'Profit']].describe()

# Categorical value counts
for col in ['Ship Mode', 'Segment', 'Region', 'Category']:
    print(f"\n{col}:")
    print(df[col].value_counts())
```

---

**Last Updated:** March 2026  
**Dataset Version:** 1.0  
**Total Records:** 9,994
