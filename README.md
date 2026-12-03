Olist Brazilian E-Commerce Analysis

SQL and statistical analysis of 100K Brazilian e-commerce orders: retention, delivery performance, and customer satisfaction.

How to reproduce:

1. Clone the repo and install dependencies: pip install -r requirements.txt
2. Download the dataset from Kaggle (free account required) https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
3. Unzip CSVs into data/raw/
4. From the project root, run: python src/load_data.py

This creates data/olist.db, which the SQL files in sql/ query.