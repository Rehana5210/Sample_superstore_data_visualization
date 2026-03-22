"""
Column Statistics Generator
This script analyzes your Superstore dataset and generates detailed column statistics.
Run this to understand your data better before publishing to Kaggle.
"""

import pandas as pd
import numpy as np

def generate_column_statistics(file_path='Sample_Superstore.xlsx'):
    """
    Generate comprehensive column statistics from the dataset.
    """
    print("=" * 80)
    print("SUPERSTORE DATASET - COLUMN STATISTICS")
    print("=" * 80)
    
    # Load dataset
    try:
        df = pd.read_excel(file_path)
        print(f"\n✓ Dataset loaded successfully!")
        print(f"  Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    except FileNotFoundError:
        print(f"✗ Error: File '{file_path}' not found!")
        return
    
    # Dataset Overview
    print("\n" + "=" * 80)
    print("DATASET OVERVIEW")
    print("=" * 80)
    print(f"Total Records: {len(df)}")
    print(f"Total Columns: {len(df.columns)}")
    print(f"Memory Usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    # Data Quality
    print("\n" + "=" * 80)
    print("DATA QUALITY CHECKS")
    print("=" * 80)
    print(f"Duplicate Rows: {df.duplicated().sum()}")
    print(f"Missing Values:\n{df.isnull().sum()}\n")
    
    # Column-by-Column Analysis
    print("=" * 80)
    print("DETAILED COLUMN ANALYSIS")
    print("=" * 80)
    
    for col in df.columns:
        print(f"\n{'─' * 80}")
        print(f"Column: {col}")
        print(f"{'─' * 80}")
        
        # Data Type
        dtype = df[col].dtype
        print(f"Data Type: {dtype}")
        
        # Non-null Count
        non_null = df[col].notna().sum()
        null_count = df[col].isna().sum()
        print(f"Non-Null Values: {non_null} ({non_null/len(df)*100:.1f}%)")
        print(f"Null Values: {null_count}")
        
        # Unique Values
        unique = df[col].nunique()
        print(f"Unique Values: {unique}")
        
        # Type-specific Statistics
        if df[col].dtype in ['int64', 'float64']:
            # Numerical Column
            print(f"\nNumerical Statistics:")
            print(f"  Mean: {df[col].mean():.2f}")
            print(f"  Median: {df[col].median():.2f}")
            print(f"  Std Dev: {df[col].std():.2f}")
            print(f"  Min: {df[col].min():.2f}")
            print(f"  Max: {df[col].max():.2f}")
            print(f"  Q1 (25%): {df[col].quantile(0.25):.2f}")
            print(f"  Q3 (75%): {df[col].quantile(0.75):.2f}")
            
            # Special Note for Profit
            if col == 'Profit':
                negative_count = (df[col] < 0).sum()
                print(f"\n  ⚠ IMPORTANT: {negative_count} orders have NEGATIVE profit (losses)")
                print(f"     Min Loss: ${df[col].min():.2f}")
                print(f"     Percentage of Loss Orders: {negative_count/len(df)*100:.1f}%")
        else:
            # Categorical Column
            print(f"\nTop 10 Values:")
            value_counts = df[col].value_counts().head(10)
            for idx, (value, count) in enumerate(value_counts.items(), 1):
                percentage = count / len(df) * 100
                print(f"  {idx}. {value}: {count} ({percentage:.1f}%)")
    
    # Correlation Analysis
    print("\n" + "=" * 80)
    print("NUMERICAL CORRELATION ANALYSIS")
    print("=" * 80)
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    if len(numerical_cols) > 0:
        correlation = df[numerical_cols].corr()
        print("\nCorrelation Matrix:")
        print(correlation)
        
        # Profit Correlations (most important)
        if 'Profit' in correlation.columns:
            print("\nProfit Correlations (sorted):")
            profit_corr = correlation['Profit'].sort_values(ascending=False)
            for col_name, corr_val in profit_corr.items():
                if col_name != 'Profit':
                    print(f"  {col_name}: {corr_val:.3f}")
    
    # Category Breakdown
    print("\n" + "=" * 80)
    print("PRODUCT CATEGORY ANALYSIS")
    print("=" * 80)
    
    print("\nCategory Distribution:")
    category_stats = df.groupby('Category').agg({
        'Sales': ['sum', 'mean', 'count'],
        'Profit': ['sum', 'mean'],
        'Discount': 'mean',
        'Quantity': 'mean'
    }).round(2)
    print(category_stats)
    
    print("\nSub-Category Performance (Top 10 by Sales):")
    subcat_stats = df.groupby('Sub-Category').agg({
        'Sales': ['sum', 'mean', 'count'],
        'Profit': ['sum', 'mean'],
    }).round(2).sort_values(('Sales', 'sum'), ascending=False).head(10)
    print(subcat_stats)
    
    # Regional Analysis
    print("\n" + "=" * 80)
    print("REGIONAL ANALYSIS")
    print("=" * 80)
    
    regional_stats = df.groupby('Region').agg({
        'Sales': ['sum', 'mean'],
        'Profit': ['sum', 'mean'],
        'Order ID': 'count',
        'Discount': 'mean'
    }).round(2)
    regional_stats.columns = ['Total_Sales', 'Avg_Sales', 'Total_Profit', 'Avg_Profit', 'Order_Count', 'Avg_Discount']
    print(regional_stats)
    
    # Shipping Mode Analysis
    print("\n" + "=" * 80)
    print("SHIPPING MODE ANALYSIS")
    print("=" * 80)
    
    shipping_stats = df.groupby('Ship Mode').agg({
        'Sales': ['sum', 'count', 'mean'],
        'Profit': ['sum', 'mean'],
        'Discount': 'mean'
    }).round(2)
    print(shipping_stats)
    
    # Customer Segment Analysis
    print("\n" + "=" * 80)
    print("CUSTOMER SEGMENT ANALYSIS")
    print("=" * 80)
    
    segment_stats = df.groupby('Segment').agg({
        'Sales': ['sum', 'count', 'mean'],
        'Profit': ['sum', 'mean'],
        'Discount': 'mean',
        'Quantity': 'mean'
    }).round(2)
    print(segment_stats)
    
    # Discount Impact
    print("\n" + "=" * 80)
    print("DISCOUNT IMPACT ANALYSIS")
    print("=" * 80)
    
    # Create discount brackets
    df['Discount_Bracket'] = pd.cut(df['Discount'], 
                                     bins=[0, 0.01, 0.05, 0.1, 0.2, 1.0],
                                     labels=['No Discount (0%)', 'Low (0-5%)', 'Medium (5-10%)', 'High (10-20%)', 'Very High (20%+)'])
    
    discount_analysis = df.groupby('Discount_Bracket', observed=True).agg({
        'Sales': ['count', 'mean'],
        'Profit': ['mean', 'sum'],
        'Discount': 'mean'
    }).round(2)
    print(discount_analysis)
    
    # Summary Statistics
    print("\n" + "=" * 80)
    print("KEY FINDINGS SUMMARY")
    print("=" * 80)
    
    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()
    profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0
    loss_orders = (df['Profit'] < 0).sum()
    
    print(f"\nTotal Sales: ${total_sales:,.2f}")
    print(f"Total Profit: ${total_profit:,.2f}")
    print(f"Overall Profit Margin: {profit_margin:.2f}%")
    print(f"Orders with Loss: {loss_orders} ({loss_orders/len(df)*100:.1f}%)")
    print(f"Average Order Value: ${df['Sales'].mean():.2f}")
    print(f"Average Profit per Order: ${df['Profit'].mean():.2f}")
    
    # Best and Worst
    print(f"\nBest Performing Region: {df.groupby('Region')['Profit'].sum().idxmax()}")
    print(f"Worst Performing Region: {df.groupby('Region')['Profit'].sum().idxmin()}")
    print(f"Most Profitable Category: {df.groupby('Category')['Profit'].sum().idxmax()}")
    print(f"Best Sub-Category: {df.groupby('Sub-Category')['Profit'].sum().idxmax()}")
    print(f"Worst Sub-Category: {df.groupby('Sub-Category')['Profit'].sum().idxmin()}")
    
    print("\n" + "=" * 80)
    print("Analysis Complete! ✓")
    print("=" * 80)
    
    return df

if __name__ == "__main__":
    # Run the analysis
    df = generate_column_statistics()
    
    # Optional: Save summary to CSV
    print("\n📊 Tip: You can export these results by adding export code below")
