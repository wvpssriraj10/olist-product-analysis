# Olist E-Commerce Product Analysis 📊

This repository contains a product analysis of the Brazilian e-commerce platform Olist, focusing on identifying systematic customer friction points by analyzing ~100,000 orders.

## 🚀 Executive Insights

1. **The Delivery Reliability Cliff:** Olist enjoys a strong overall 4.09/5.0 average review score. However, when orders miss their estimated delivery date (7.76% of all orders), the average score plummets to 2.57. Consistency matters more than absolute speed.
2. **Pain Points in Specific Verticals:** Categories like *Office Furniture* (3.63 score, 9% delay rate) and *Audio* (3.83 score, 12.6% delay rate) struggle with logistics, driving dissatisfaction.
3. **Review Friction:** Reviews left *without* a text comment average 4.38, while reviews *with* comments average 3.67. High-friction text prompts naturally filter for angry customers.

## 📉 Data Visualizations

### The Delay Cliff
The impact of missing an estimated delivery deadline on user satisfaction.
![Impact of Delivery Delay](delay_vs_rating.png)

### Delivery Time vs Satisfaction
As the average fulfillment timeline increases, ratings reliably drop.
![Delivery Time by Review Score](delivery_time_vs_rating.png)

### Friction Categories
Focusing on categories with >100 reviews, these segments present the most risk to platform reputation.
![Worst Rated Categories](worst_categories.png)

### Score Distribution
The marketplace is healthy, but the secondary peak at 1-star highlights the severity of logistical failures.
![Review Distribution](rating_distribution.png)

## 💡 Top 5 Product Recommendations

1. **Implement a Dynamic "Delivery Buffer":** Adjust the expected delivery date algorithm to include a dynamic safety buffer. Overestimating transit time is statistically safer than missing an aggressive deadline.
2. **Proactive Customer Recovery:** Build a CRM automation that triggers an apology and concession (e.g., free shipping on the next order) the moment an order misses its estimated date—before the customer leaves a 1-star review.
3. **Establish Freight Guidelines for High-Friction Items:** Enforce mandatory specialized freight for heavy/bulky categories (like Office Furniture) rather than relying on standard carriers that cause delays.
4. **Low-Friction Review UX:** Redesign the review prompt. Prioritize one-tap positive tags and photo uploads rather than large text boxes, which only encourage complaints. 
5. **Seller Fulfillment SLAs:** Introduce a public seller "Fulfillment Score" tied to dispatch speeds, dynamically deprioritizing slow-shipping sellers in marketplace search results.

## ⚙️ Methodology

* **Stack:** Python (Pandas, Seaborn, Matplotlib).
* **Process:** Parsed string timestamps into time-deltas. Re-aggregated `order_items` using statistical mode for primary categories to prevent duplicating order scores. 
* **Key Assumption:** Classified orders as "delayed" strictly if actual customer delivery exceeded the stated estimate. Used the presence of comment text as a proxy for negative friction.
