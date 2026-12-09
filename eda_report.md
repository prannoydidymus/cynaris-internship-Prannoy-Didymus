# EDA REPORT

The dataset contained 1000 rows and 9 columns, including both numerical and categorical data. Numerical column includes A,B,E,H and I while C,D,F and G contain categorical values. Statistics show that column A,B and E contain large  number of numerical values with column H and I with fewer values.

As for the missing value analysis it is determined that column D has the highest amount of mussing entries, with 133 missing values.Column B contains 84 missing values and column A contains 83 missing values.Columns H and I represent complete data such that they contain no missing entries.

One suspicious observation is that the dataset containing 10 duplicate rows. Column F also contain inconsistent text format, such as "trim" and "spaced", which may be treated in a different category. This may affect category count and analysis results.

To improve data quality,duplicate values or entries should be identified and removed. Missing values should be handled using suitable methods depending on the column using numpy ones,zero or random methods.Extra space must be removed to provide a cleaned dataset using strip method.Finally the cleaned dataset should be analyzed again to verify consistency.

Overall, this EDA helps identify data-quality problems and prepares the dataset for reliable analysis.
