import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

orders = pd.read_csv('olist_orders_dataset.csv')
reviews = pd.read_csv('olist_order_reviews_dataset.csv')
items = pd.read_csv('olist_order_items_dataset.csv')
products = pd.read_csv('olist_products_dataset.csv')
translations = pd.read_csv('product_category_name_translation.csv')

# Convert necessary columns to calculate delivery metrics
date_cols = ['order_purchase_timestamp', 'order_approved_at', 
             'order_delivered_carrier_date', 'order_delivered_customer_date', 
             'order_estimated_delivery_date']
for col in date_cols:
    orders[col] = pd.to_datetime(orders[col])

orders['delivery_time_days'] = (orders['order_delivered_customer_date'] - orders['order_purchase_timestamp']).dt.total_seconds() / (24*3600)
orders['estimated_delivery_time_days'] = (orders['order_estimated_delivery_date'] - orders['order_purchase_timestamp']).dt.total_seconds() / (24*3600)
orders['delivery_delay_days'] = (orders['order_delivered_customer_date'] - orders['order_estimated_delivery_date']).dt.total_seconds() / (24*3600)
orders['is_delayed'] = orders['delivery_delay_days'] > 0

# Merge all relational data, tracking item counts to avoid duplicate order scores
df = orders.merge(reviews, on='order_id', how='left')
items_prod = items.merge(products, on='product_id', how='left').merge(translations, on='product_category_name', how='left')

order_items_summary = items_prod.groupby('order_id').agg({
    'product_category_name_english': lambda x: x.mode()[0] if not x.mode().empty else 'Unknown',
    'price': 'sum',
    'freight_value': 'sum',
    'product_photos_qty': 'mean'
}).reset_index()

df = df.merge(order_items_summary, on='order_id', how='left')
df = df.dropna(subset=['review_score'])

print("--- Overall Stats ---")
print(f"Total reviews analyzed: {len(df)}")
print(f"Average review score: {df['review_score'].mean():.2f}")
print(f"Delayed orders %: {(df['is_delayed'].sum() / len(df)) * 100:.2f}%")

plt.figure(figsize=(8, 5))
sns.countplot(data=df, x='review_score', palette='viridis')
plt.title('Distribution of Review Scores')
plt.xlabel('Review Score')
plt.ylabel('Count')
plt.savefig('rating_distribution.png', bbox_inches='tight')
plt.close()

plt.figure(figsize=(8, 5))
sns.barplot(data=df, x='is_delayed', y='review_score', palette='Set2')
plt.title('Impact of Delivery Delay on Review Score')
plt.xlabel('Is Delivery Delayed?')
plt.ylabel('Average Review Score')
plt.xticks([0, 1], ['On Time / Early', 'Delayed'])
plt.savefig('delay_vs_rating.png', bbox_inches='tight')
plt.close()

print("\n--- Delay Impact ---")
delay_stats = df.groupby('is_delayed')['review_score'].mean()
print(delay_stats)

plt.figure(figsize=(8, 5))
df_cap = df[df['delivery_time_days'] <= 60]
sns.pointplot(data=df_cap, x='review_score', y='delivery_time_days', color='#2b8cbe')
plt.title('Average Delivery Time by Review Score')
plt.xlabel('Review Score')
plt.ylabel('Average Delivery Time (Days)')
plt.savefig('delivery_time_vs_rating.png', bbox_inches='tight')
plt.close()

# Generate product categories performance plot (min 100 reviews)
cat_stats = df.groupby('product_category_name_english').agg({
    'review_score': ['mean', 'count'],
    'is_delayed': 'mean'
})
cat_stats.columns = ['avg_score', 'review_count', 'delay_rate']
cat_stats = cat_stats[cat_stats['review_count'] >= 100]

worst_cats = cat_stats.sort_values('avg_score').head(10)
best_cats = cat_stats.sort_values('avg_score', ascending=False).head(10)

plt.figure(figsize=(12, 6))
sns.barplot(x=worst_cats['avg_score'], y=worst_cats.index, palette='Reds_r')
plt.title('Top 10 Worst Rated Product Categories (Min 100 Reviews)')
plt.xlabel('Average Review Score')
plt.ylabel('Product Category')
plt.xlim(0, 5)
plt.savefig('worst_categories.png', bbox_inches='tight')
plt.close()

print("\n--- Top 5 Worst Categories ---")
print(worst_cats.head(5))

print("\n--- Correlation Analysis ---")
corr_cols = ['review_score', 'delivery_time_days', 'delivery_delay_days', 'price', 'freight_value', 'product_photos_qty']
corr = df[corr_cols].corr()
print(corr['review_score'])

# Analyze score difference between commented and non-commented reviews
df['has_comment'] = df['review_comment_message'].notna()
comment_stats = df.groupby('has_comment')['review_score'].mean()
print("\n--- Comment Impact ---")
print(comment_stats)

print("\nAnalysis complete. Visualizations saved.")
