import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def load_data():
    df = pd.read_csv('sales_data.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.strftime('%Y-%m')
    return df

def create_sales_by_category_chart(df):
    plt.figure(figsize=(10, 6))
    category_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
    
    bars = plt.bar(category_sales.index, category_sales.values, 
                   color=['#FF6B6B', '#4ECDC4'], alpha=0.8)
    
    plt.title('Total Sales by Category', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Category', fontsize=12)
    plt.ylabel('Sales ($)', fontsize=12)
    plt.xticks(rotation=45)
    
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 50,
                f'${height:,.0f}', ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('sales_by_category.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_sales_trend_chart(df):
    plt.figure(figsize=(12, 6))
    monthly_sales = df.groupby('Month')['Sales'].sum()
    
    plt.plot(monthly_sales.index, monthly_sales.values, 
             marker='o', linewidth=3, markersize=8, color='#FF6B6B')
    
    plt.title('Monthly Sales Trend', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Sales ($)', fontsize=12)
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    
    for i, v in enumerate(monthly_sales.values):
        plt.text(i, v + 200, f'${v:,.0f}', ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('sales_trend.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_regional_analysis_chart(df):
    plt.figure(figsize=(10, 8))
    regional_sales = df.groupby('Region')['Sales'].sum()
    
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    wedges, texts, autotexts = plt.pie(regional_sales.values, 
                                      labels=regional_sales.index,
                                      autopct='%1.1f%%',
                                      colors=colors,
                                      explode=(0.05, 0.05, 0.05, 0.05),
                                      shadow=True,
                                      startangle=90)
    
    plt.title('Sales Distribution by Region', fontsize=16, fontweight='bold', pad=20)
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(10)
    
    plt.tight_layout()
    plt.savefig('regional_sales.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_customer_demographics_chart(df):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    ax1.hist(df['Customer_Age'], bins=15, color='#4ECDC4', alpha=0.7, edgecolor='black')
    ax1.set_title('Customer Age Distribution', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Age')
    ax1.set_ylabel('Frequency')
    ax1.grid(True, alpha=0.3)
    
    gender_counts = df['Customer_Gender'].value_counts()
    ax2.bar(gender_counts.index, gender_counts.values, 
            color=['#FF6B6B', '#45B7D1'], alpha=0.8)
    ax2.set_title('Customer Gender Distribution', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Gender')
    ax2.set_ylabel('Count')
    
    for i, v in enumerate(gender_counts.values):
        ax2.text(i, v + 0.5, str(v), ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('customer_demographics.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_correlation_heatmap(df):
    plt.figure(figsize=(10, 8))
    
    numerical_cols = ['Sales', 'Units_Sold', 'Customer_Age']
    correlation_matrix = df[numerical_cols].corr()
    
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0,
                square=True, linewidths=0.5, cbar_kws={"shrink": .8})
    
    plt.title('Correlation Matrix of Numerical Variables', fontsize=16, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('correlation_heatmap.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_top_products_chart(df):
    plt.figure(figsize=(12, 8))
    
    top_products = df.groupby('Product')['Sales'].sum().sort_values(ascending=True).tail(10)
    
    bars = plt.barh(range(len(top_products)), top_products.values, color='#96CEB4', alpha=0.8)
    plt.yticks(range(len(top_products)), top_products.index)
    
    plt.title('Top 10 Products by Sales', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Sales ($)', fontsize=12)
    plt.ylabel('Product', fontsize=12)
    
    for i, bar in enumerate(bars):
        width = bar.get_width()
        plt.text(width + 10, bar.get_y() + bar.get_height()/2,
                f'${width:,.0f}', ha='left', va='center', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('top_products.png', dpi=300, bbox_inches='tight')
    plt.show()

def generate_summary_stats(df):
    print("="*60)
    print("DATA VISUALIZATION SUMMARY REPORT")
    print("="*60)
    print(f"Total Records: {len(df)}")
    print(f"Date Range: {df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}")
    print(f"Total Sales: ${df['Sales'].sum():,.2f}")
    print(f"Average Sale: ${df['Sales'].mean():.2f}")
    print(f"Total Units Sold: {df['Units_Sold'].sum()}")
    print("\nTop 5 Products by Sales:")
    top_5 = df.groupby('Product')['Sales'].sum().sort_values(ascending=False).head(5)
    for product, sales in top_5.items():
        print(f"  {product}: ${sales:,.2f}")
    print("\nSales by Category:")
    category_sales = df.groupby('Category')['Sales'].sum()
    for category, sales in category_sales.items():
        print(f"  {category}: ${sales:,.2f}")
    print("="*60)

def main():
    print("Loading data...")
    df = load_data()
    
    print("Generating summary statistics...")
    generate_summary_stats(df)
    
    print("Creating visualizations...")
    print("1. Sales by Category Chart")
    create_sales_by_category_chart(df)
    
    print("2. Sales Trend Chart")
    create_sales_trend_chart(df)
    
    print("3. Regional Analysis Chart")
    create_regional_analysis_chart(df)
    
    print("4. Customer Demographics Charts")
    create_customer_demographics_chart(df)
    
    print("5. Correlation Heatmap")
    create_correlation_heatmap(df)
    
    print("6. Top Products Chart")
    create_top_products_chart(df)
    
    print("\nAll visualizations have been created and saved as PNG files!")
    print("Generated files:")
    print("- sales_by_category.png")
    print("- sales_trend.png") 
    print("- regional_sales.png")
    print("- customer_demographics.png")
    print("- correlation_heatmap.png")
    print("- top_products.png")

if __name__ == "__main__":
    main()
