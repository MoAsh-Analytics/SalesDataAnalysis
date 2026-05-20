# Jupyter Notebook Visualization Guide

This guide provides copy-pasteable Python cells that you can run in your `Hello.ipynb` notebook to create highly professional, interactive, and publication-quality visualizations for the sales dataset.

Make sure you have loaded the dataset first in your notebook, which you already did:
```python
import pandas as pd
df = pd.read_csv(r'D:\ASH-LAB_Projects\01_project\01_Datasets\sales_data.csv')
df['Date'] = pd.to_datetime(df['Date'])
```

---

## 1. Interactive Trend Chart (Plotly)
**Purpose**: An interactive timeline showing monthly revenue and profit with sliders and hovering tooltips.

*Copy and run this cell:*
```python
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Aggregate monthly data
df['Year_Month'] = df['Date'].dt.to_period('M').astype(str)
monthly = df.groupby('Year_Month')[['Revenue', 'Profit']].sum().reset_index()

fig = make_subplots(specs=[[{"secondary_y": False}]])

# Add Revenue Area
fig.add_trace(go.Scatter(
    x=monthly['Year_Month'], y=monthly['Revenue'],
    mode='lines+markers', name='Total Revenue',
    line=dict(color='#319795', width=3),
    fill='tozeroy', fillcolor='rgba(49, 151, 149, 0.15)',
    hovertemplate="Month: %{x}<br>Revenue: $%{y:,.0f}<extra></extra>"
))

# Add Profit Area
fig.add_trace(go.Scatter(
    x=monthly['Year_Month'], y=monthly['Profit'],
    mode='lines+markers', name='Net Profit',
    line=dict(color='#DD6B20', width=3),
    fill='tozeroy', fillcolor='rgba(221, 107, 32, 0.15)',
    hovertemplate="Month: %{x}<br>Profit: $%{y:,.0f}<extra></extra>"
))

fig.update_layout(
    title=dict(
        text='<b>Monthly Financial Performance (Revenue vs Profit)</b>',
        font=dict(size=18, color='#1A365D')
    ),
    xaxis=dict(
        title='Timeline (Year-Month)',
        tickangle=45,
        gridcolor='#E2E8F0',
        rangeslider=dict(visible=True) # Adds timeline slider
    ),
    yaxis=dict(
        title='Financial Amount ($)',
        gridcolor='#E2E8F0'
    ),
    plot_bgcolor='#F8F9FA',
    paper_bgcolor='#FFFFFF',
    legend=dict(x=0.02, y=0.98, bordercolor='#E2E8F0', borderwidth=1),
    height=600
)

fig.show()
```

---

## 2. Dynamic Country Analysis (Plotly)
**Purpose**: A clean interactive horizontal bar chart showing sales distribution across countries.

*Copy and run this cell:*
```python
import plotly.express as px

country_data = df.groupby('Country')[['Revenue', 'Profit']].sum().sort_values(by='Revenue').reset_index()

fig = px.bar(
    country_data, 
    y='Country', 
    x=['Revenue', 'Profit'],
    title='<b>Revenue & Profit Contribution by Country</b>',
    orientation='h',
    color_discrete_sequence=['#1A365D', '#48BB78'],
    barmode='group'
)

fig.update_layout(
    xaxis_title='Financial Value ($)',
    yaxis_title='Country',
    plot_bgcolor='#F8F9FA',
    paper_bgcolor='#FFFFFF',
    legend=dict(title='Metric', bordercolor='#E2E8F0', borderwidth=1),
    height=500
)

fig.update_traces(
    hovertemplate="Country: %{y}<br>Value: $%{x:,.0f}<extra></extra>"
)

fig.show()
```

---

## 3. Product Sub-Category Treemap (Plotly)
**Purpose**: A hierarchical breakdown showing how revenue is divided among categories and sub-categories. Treemaps are outstanding for showcasing multi-level category structures.

*Copy and run this cell:*
```python
import plotly.express as px

# Prepare aggregated hierarchy
tree_data = df.groupby(['Product_Category', 'Sub_Category'])['Revenue'].sum().reset_index()

fig = px.treemap(
    tree_data, 
    path=['Product_Category', 'Sub_Category'], 
    values='Revenue',
    color='Revenue',
    color_continuous_scale='teal',
    title='<b>Sales Concentration Hierarchical Tree Map</b>'
)

fig.update_layout(
    margin=dict(t=50, l=10, r=10, b=10),
    height=600
)

fig.show()
```

---

## 4. Demographics Heatmap (Seaborn / Matplotlib)
**Purpose**: A stunning publication-ready static heatmap revealing which demographic sectors drive the most revenue.

*Copy and run this cell:*
```python
import matplotlib.pyplot as plt
import seaborn as sns

pivot_table = df.pivot_table(
    index='Age_Group', 
    columns='Customer_Gender', 
    values='Revenue', 
    aggfunc='sum'
)

# Reorder age groups logically
age_order = ['Youth (<25)', 'Young Adults (25-34)', 'Adults (35-64)', 'Seniors (64+)']
pivot_table = pivot_table.reindex(age_order)

plt.figure(figsize=(8, 5), dpi=120)
ax = sns.heatmap(
    pivot_table, 
    annot=True, 
    fmt=",.0f", 
    cmap="YlGnBu", 
    cbar=True, 
    linewidths=1.5,
    cbar_kws={'label': 'Revenue ($)'},
    annot_kws={"size": 11, "weight": "bold"}
)

plt.title('Customer Segment Analysis: Revenue Heatmap ($)', pad=20, weight='bold', color='#1A365D', size=14)
plt.ylabel('Age Group', labelpad=12, color='#4A5568')
plt.xlabel('Gender', labelpad=12, color='#4A5568')
plt.xticks(fontsize=10, weight='bold')
plt.yticks(rotation=0)
plt.tight_layout()
plt.show()
```

---

## 5. Age vs Profit Margins (Seaborn / Matplotlib)
**Purpose**: Distribution density showing how margins behave across customer ages.

*Copy and run this cell:*
```python
import matplotlib.pyplot as plt
import seaborn as sns

df_clean = df[df['Revenue'] > 0].copy()
df_clean['Profit_Margin'] = (df_clean['Profit'] / df_clean['Revenue']) * 100

plt.figure(figsize=(10, 5), dpi=120)
sns.kdeplot(
    data=df_clean, 
    x='Customer_Age', 
    y='Profit_Margin', 
    fill=True, 
    cmap="crest", 
    thresh=0.05, 
    levels=10
)

plt.title('Bivariate Density: Customer Age vs Profit Margin (%)', pad=20, weight='bold', color='#1A365D', size=14)
plt.xlabel('Customer Age', labelpad=12, color='#4A5568')
plt.ylabel('Profit Margin (%)', labelpad=12, color='#4A5568')
plt.xlim(15, 75)
plt.ylim(0, 100)
plt.tight_layout()
plt.show()
```
