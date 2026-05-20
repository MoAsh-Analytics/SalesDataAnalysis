import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set high DPI and premium style
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'figure.dpi': 150,
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 14,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'figure.titlesize': 16,
    'figure.facecolor': '#FFFFFF',
    'axes.facecolor': '#F8F9FA',
    'grid.color': '#E9ECEF'
})

# Palette definition (vibrant yet professional corporate palette)
PRIMARY_COLOR = '#1A365D'  # Deep Slate Navy
SECONDARY_COLOR = '#319795'  # Teal
ACCENT_COLOR = '#DD6B20'  # Warm Coral
MUTED_NAVY = '#4A5568'
PASTEL_GREEN = '#48BB78'

def load_data():
    csv_path = r'D:\ASH-LAB_Projects\01_project\01_Datasets\sales_data.csv'
    print(f"Loading dataset from: {csv_path}...")
    df = pd.read_csv(csv_path)
    df['Date'] = pd.to_datetime(df['Date'])
    df['Year_Month'] = df['Date'].dt.to_period('M')
    return df

def generate_trend_chart(df, output_dir):
    """1. Sales & Profit Monthly Trend"""
    print("Generating Monthly Trend Chart...")
    monthly_data = df.groupby('Year_Month')[['Revenue', 'Profit']].sum().reset_index()
    monthly_data['Year_Month_Str'] = monthly_data['Year_Month'].astype(str)
    
    plt.figure(figsize=(12, 6))
    plt.fill_between(monthly_data['Year_Month_Str'], monthly_data['Revenue'], color=SECONDARY_COLOR, alpha=0.15, label='Total Revenue')
    plt.plot(monthly_data['Year_Month_Str'], monthly_data['Revenue'], color=SECONDARY_COLOR, linewidth=2.5, marker='o', markersize=5)
    
    plt.fill_between(monthly_data['Year_Month_Str'], monthly_data['Profit'], color=ACCENT_COLOR, alpha=0.2, label='Net Profit')
    plt.plot(monthly_data['Year_Month_Str'], monthly_data['Profit'], color=ACCENT_COLOR, linewidth=2.5, marker='s', markersize=5)
    
    plt.title('Monthly Revenue & Profit Trends (2011 - 2016)', pad=20, weight='bold', color=PRIMARY_COLOR)
    plt.xlabel('Timeline (Year-Month)', labelpad=12, color=MUTED_NAVY)
    plt.ylabel('Amount ($ in millions)', labelpad=12, color=MUTED_NAVY)
    
    # Format labels
    ticks = range(0, len(monthly_data), 3)
    plt.xticks(ticks, [monthly_data['Year_Month_Str'].iloc[i] for i in ticks], rotation=45)
    
    # Format y-axis values to millions
    current_values = plt.gca().get_yticks()
    plt.gca().set_yticklabels([f"${x*1e-6:.1f}M" for x in current_values])
    
    plt.legend(frameon=True, facecolor='#FFFFFF', edgecolor='#E2E8F0', loc='upper left')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '01_monthly_trends.png'), dpi=300)
    plt.close()

def generate_country_chart(df, output_dir):
    """2. Sales & Profit by Country"""
    print("Generating Country Performance Chart...")
    country_data = df.groupby('Country')[['Revenue', 'Profit']].sum().sort_values(by='Revenue', ascending=False).reset_index()
    
    # Melt dataframe for seaborn grouped plotting
    melted = pd.melt(country_data, id_vars=['Country'], value_vars=['Revenue', 'Profit'], 
                     var_name='Metric', value_name='Amount')
    
    plt.figure(figsize=(10, 6))
    ax = sns.barplot(x='Country', y='Amount', hue='Metric', data=melted, palette=[PRIMARY_COLOR, PASTEL_GREEN])
    
    plt.title('Total Revenue & Profit by Country', pad=20, weight='bold', color=PRIMARY_COLOR)
    plt.xlabel('Country', labelpad=12, color=MUTED_NAVY)
    plt.ylabel('Total Value ($ in millions)', labelpad=12, color=MUTED_NAVY)
    
    # Format y-axis to millions
    current_values = plt.gca().get_yticks()
    plt.gca().set_yticklabels([f"${x*1e-6:.1f}M" for x in current_values])
    
    # Add values on top of bars
    for p in ax.patches:
        h = p.get_height()
        if h > 0:
            ax.annotate(f"${h*1e-6:.1f}M", 
                        (p.get_x() + p.get_width() / 2., h), 
                        ha='center', va='center', 
                        xytext=(0, 8), 
                        textcoords='offset points', 
                        fontsize=9, weight='bold', color=MUTED_NAVY)
            
    plt.legend(frameon=True, facecolor='#FFFFFF', edgecolor='#E2E8F0')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '02_country_performance.png'), dpi=300)
    plt.close()

def generate_category_chart(df, output_dir):
    """3. Profit Margin by Product Category"""
    print("Generating Product Category Profit Margin Chart...")
    
    plt.figure(figsize=(10, 6))
    
    # Calculate Profit Margin for boxplotting
    # To avoid division by zero or negative revenues skewing box plots, let's filter slightly or show pure Profit per item
    df_filtered = df[df['Revenue'] > 0].copy()
    df_filtered['Profit_Margin'] = (df_filtered['Profit'] / df_filtered['Revenue']) * 100
    
    ax = sns.boxplot(x='Product_Category', y='Profit_Margin', data=df_filtered, 
                     palette=[PRIMARY_COLOR, SECONDARY_COLOR, ACCENT_COLOR], width=0.5,
                     showfliers=False)  # Hide outliers to focus on the distributions
    
    plt.title('Profit Margin Distribution by Product Category', pad=20, weight='bold', color=PRIMARY_COLOR)
    plt.xlabel('Product Category', labelpad=12, color=MUTED_NAVY)
    plt.ylabel('Profit Margin (%)', labelpad=12, color=MUTED_NAVY)
    
    # Add category counts to x-labels
    counts = df['Product_Category'].value_counts()
    ax.set_xticklabels([f"{cat}\n(n={counts[cat]:,})" for cat in ['Accessories', 'Clothing', 'Bikes']])
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '03_category_profit_margins.png'), dpi=300)
    plt.close()

def generate_demographic_chart(df, output_dir):
    """4. Sales Breakdown by Customer Demographics (Age Group & Gender)"""
    print("Generating Demographics Breakdown Chart...")
    demo = df.groupby(['Age_Group', 'Customer_Gender'])['Revenue'].sum().reset_index()
    
    # Order age groups logically
    age_order = ['Youth (<25)', 'Young Adults (25-34)', 'Adults (35-64)', 'Seniors (64+)']
    demo['Age_Group'] = pd.Categorical(demo['Age_Group'], categories=age_order, ordered=True)
    demo = demo.sort_values('Age_Group')
    
    plt.figure(figsize=(10, 6))
    ax = sns.barplot(x='Age_Group', y='Revenue', hue='Customer_Gender', data=demo, palette=['#E53E3E', '#3182CE'])
    
    plt.title('Revenue by Age Group and Customer Gender', pad=20, weight='bold', color=PRIMARY_COLOR)
    plt.xlabel('Customer Age Group', labelpad=12, color=MUTED_NAVY)
    plt.ylabel('Revenue ($ in millions)', labelpad=12, color=MUTED_NAVY)
    
    # Format y-axis to millions
    current_values = plt.gca().get_yticks()
    plt.gca().set_yticklabels([f"${x*1e-6:.1f}M" for x in current_values])
    
    # Add labels to bars
    for p in ax.patches:
        h = p.get_height()
        if h > 0:
            ax.annotate(f"${h*1e-6:.1f}M", 
                        (p.get_x() + p.get_width() / 2., h), 
                        ha='center', va='center', 
                        xytext=(0, 6), 
                        textcoords='offset points', 
                        fontsize=8, weight='bold', color=MUTED_NAVY)
            
    plt.legend(title='Gender', frameon=True, facecolor='#FFFFFF', edgecolor='#E2E8F0')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '04_demographic_breakdown.png'), dpi=300)
    plt.close()

def generate_correlation_matrix(df, output_dir):
    """5. Correlation Matrix Heatmap of Financial and Numerical Indicators"""
    print("Generating Correlation Matrix Heatmap...")
    numerical_cols = ['Customer_Age', 'Order_Quantity', 'Unit_Cost', 'Unit_Price', 'Cost', 'Revenue', 'Profit']
    corr = df[numerical_cols].corr()
    
    plt.figure(figsize=(8, 6))
    
    # Premium styled heatmap
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, center=0,
                square=True, linewidths=.8, cbar_kws={"shrink": .8},
                annot_kws={"size": 10, "weight": "bold"})
    
    plt.title('Correlation Analysis of Key Financial Metrics', pad=20, weight='bold', color=PRIMARY_COLOR)
    plt.xticks(rotation=45, ha='right')
    plt.yticks(rotation=0)
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '05_metrics_correlation.png'), dpi=300)
    plt.close()

def main():
    output_dir = r'D:\ASH-LAB_Projects\01_project\03_Outputs'
    os.makedirs(output_dir, exist_ok=True)
    
    try:
        df = load_data()
        
        generate_trend_chart(df, output_dir)
        generate_country_chart(df, output_dir)
        generate_category_chart(df, output_dir)
        generate_demographic_chart(df, output_dir)
        generate_correlation_matrix(df, output_dir)
        
        print("\nSUCCESS: All publication-quality static charts successfully generated!")
        print(f"Charts saved in: {output_dir}")
        
    except Exception as e:
        print(f"\nERROR: Failed to generate charts: {str(e)}")

if __name__ == '__main__':
    main()
