# Week 4 Learning Notes

## Exploratory Data Analysis
1. Inspect rows, columns, data types and sample records.
2. Check missing values, duplicates and unusual values.
3. Use descriptive statistics for numerical columns.
4. Compare categories using counts, average spend and total revenue.
5. Visualize distributions, category comparisons, monthly trends and correlations.
6. Interpret findings in the business context while avoiding causal claims.

## Feature Engineering
- Extract month, quarter, weekday and weekend from visit dates.
- Group customer ages into readable age bands.
- Calculate spend per service minute.
- Calculate visit frequency and a repeat-customer indicator.
- One-hot encode categorical fields for model input.

## Good practice
- Document assumptions and transformations.
- Check whether features make sense to the business.
- Avoid data leakage: fit learned transformations on training data only.
- Correlation does not prove causation.
- The supplied dataset is synthetic and intended only for practice.
