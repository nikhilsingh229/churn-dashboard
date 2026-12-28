# Customer Churn and Revenue at Risk

**Live dashboard:** https://nikhil-churn-dashboard.streamlit.app/

## Problem
Which customers are likely to stop buying, how much revenue is at risk,
and whom should the business contact first?

## Data
[Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii)
from the UCI Machine Learning Repository: about 1.07 million transactions
from a UK online retailer, 2009 to 2011.

## Method
1. Cleaned the data (sheet overlap, duplicates, non-product rows, cancellations)
2. Analysed sales trends, products and countries
3. Segmented customers with RFM and studied cohort retention
4. Reproduced key analyses in SQL
5. Built a 90-day churn model with a time-based train/test split

## Findings
- Net revenue of £18.9M, peaking from September to November
- The top 20% of known customers bring 76.9% of their revenue
- Random forest AUC 0.76 and logistic regression 0.755,
  against 0.71 for a recency-only baseline
- About £542K of 90-day revenue is estimated to be at risk
  (from the logistic regression)

## Recommendation
Contact high-value, high-risk customers first. Test a win-back offer on
some of them and compare with a group that gets no offer.

## Limitations
- The data is from 2009 to 2011
- The test period includes the busy season, so churn is probably overestimated
- Identical rows were assumed to be recording errors
- Revenue at risk is a rough estimate
