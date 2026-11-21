# TechShop Sales Analysis 🛒

A data analysis of 3 months of orders (January to March) from a small online electronics shop, built with Python and Pandas.

## The problem

The shop owner had 3 months of orders and could not read his own numbers. He wanted to know:

- Where does the money come from (which cities, categories and products)?
- What sells best?
- Who are the best customers?

## The data

| File | Content |
| --- | --- |
| `orders.csv` | 60 orders: order ID, month, customer, city, product ID, quantity |
| `products.csv` | 8 products: product ID, name, category, price (TND) |

> This is a **practice dataset generated for learning**, not real company data. It was made messy on purpose.

## Cleaning

| Problem found | What I did | Why |
| --- | --- | --- |
| 5 orders had **no quantity** | Dropped them | A quantity cannot be guessed safely. The owner should send the real values, then the report can be updated. |
| 1 order (order 1038) used **product P99**, which does not exist in the product list | Dropped it | Without a price, its revenue cannot be calculated. The owner should check this product ID. |

After cleaning: **54 orders**, merged with the product table, plus a new `revenue` column (quantity × price).

## Findings

- **Revenue is falling fast:** January 4,905 TND → February 3,040 TND → March 2,200 TND, a **drop of about 55%** in 3 months.
- **Electronics brings most of the money:** 6,450 TND out of 10,145 TND total (**about 64%**).
- **The best sellers are cheap items:** chargers (39 sold), water bottles (32) and headphones (23) sell the most units, but they are not the biggest earners.
- **Sousse looks like the best city (3,750 TND), but it is mostly one order:** a single laptop sale of 1,800 TND. Without it, Sousse would drop to **3rd place**. This is an outlier.
- **5 customers spent more than 1,000 TND each:** Dhia, Khalil, Fares, Hamza and Bilel.

## Advice to the owner

1. **Act on the falling revenue first:** find out why sales dropped by more than half (competition, fewer ads, stock problems).
2. **Focus on Electronics**, and keep **chargers** well stocked, since they are the best-selling item.
3. **Do not open a new shop in Sousse based on these numbers:** its first place comes from one lucky order.
4. **Fix the data at the source:** an order form or website that refuses empty quantities and unknown product IDs would prevent these problems.

## How to run

```bash
pip install -r requirements.txt
python project.py
```

## Tools

Python · Pandas (cleaning, `merge`, `groupby`, sorting, filtering)

## Next steps

- Add charts with Matplotlib (monthly trend, revenue per category, order sizes)
- Clean up and comment the code

![Revenue per month](revenue_per_month.png)
![Revenue per city](revenue_per_city.png)
![Order sizes](order_sizes.png)