# Customer Churn Prediction Dashboard

A machine learning and Power BI project that predicts which telecom customers are likely to leave, and why.

## Tools
Python (pandas, scikit-learn), Power BI, DAX, Power Query (data transformation), Kaggle Telco Customer Churn dataset (7,043 customers)

## What I did
1. Cleaned the data and trained a logistic regression model in Python (5-fold cross-validation).
2. Scored every customer with a churn probability and a risk level (Low / Medium / High).
3. Used Power Query to create a Tenure Group column.
4. Wrote DAX measures for churn rate, revenue lost and revenue at risk.
5. Built a 5-page Power BI dashboard.
6. Designed a star schema in Power BI: one fact table (Churn) and three dimension tables (Contract, Payment Method, Internet Service).
## Data lineage
```mermaid
flowchart TD
  A["churn.csv - raw Kaggle data"] --> B["model.py - clean and score"]
  B --> C["churn_scored.csv - adds probability and risk"]
  C --> D["Power Query - adds Tenure Group, builds dimensions"]
  D --> E["Power BI model - DAX measures"]
  E --> F["Dashboard"]
```

## Dashboard pages
- **Overview:** total customers, churn rate (26.54%), churn by contract type and by tenure
- **Why customers leave:** Power BI Key Influencers
- **High-risk list:** customers most likely to leave, so a team can contact them first
- **Revenue at Risk:** monthly revenue, revenue lost, high-risk customers still active and the money they represent
- **Revenue Insights:** revenue lost by contract, average bill of customers who left vs stayed, churn rate by payment method

## Key findings
- About 1 in 4 customers churn (26.54%).
- Month-to-month customers churn at 42.7%, against 11.3% for one-year and 2.8% for two-year contracts.
- Electronic check payment and fiber optic internet are also linked to higher churn.
- Churn is highest among new customers and falls steadily as tenure increases.
- Customers who left account for $139K of $456K monthly revenue (30.5%).
- Customers who churned pay about $74 a month against $61 for those who stayed.
- 99 high-risk customers still active represent about $8.5K of monthly revenue.
## Model performance
- Accuracy: 0.804 (baseline of always predicting "stays": 0.735)
- ROC-AUC: 0.845
- Churn class at a 0.5 cut-off: precision 0.66, recall 0.55, F1 0.60

### Limitations
- The data is a public Kaggle dataset, not live company data, so results may not transfer to a real business.
- Accuracy looks high partly because most customers stay, so I compare it with the baseline and use ROC-AUC as the main measure.
- Predictions come from 5-fold cross-validation, but I did not keep a separate test set or tune the model.
- The risk cut-offs (0.4 and 0.7) were chosen by judgement, not optimised, and recall for churners is lower at a 0.5 cut-off.
- ROC-AUC shows how well customers are ranked, not that a stated probability like 0.8 is exactly 80%.
- The data is a single snapshot, so I did not test how the model holds up over time.
- - At a 0.5 cut-off the model catches about 55% of churners, so a lower cut-off would find more of them at the cost of more false alarms.

## Screenshots
![Overview](Churn%20Project%20image%201.png)
![Key Influencers 1](Churn%20Peoject%20image%202.png)
![Key Influencers 2](Churn%20Project%20iamge%203.png)
![Key Influencers 3](Churn%20project%20image%204.png)
![Key Influencers 4](Churn%20project%20image%205.png)
![Key Influencers 5](churn%20project%20image%206.png)
![Key Influencers 6](Churn%20project%20image%207.png)
![High Risk Customers](Churn%20project%20image%208.png)
![Revenue at Risk](image%209.png)
![Revenue Insights](churn%20pro%20image%2011.png)
![Revenue Insights 2](churn%20pro%20image%2012.png)
## Data model (star schema)
![Star schema](star-schema.png)
## Files
- `model.py` – model code
- `churn_scored.csv` – data with predictions
- `Churn Dashboard.pbix` – Power BI file
