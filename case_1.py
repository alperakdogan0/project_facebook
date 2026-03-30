import pandas as pd
from scipy.stats import shapiro, levene, ttest_ind

pd.set_option('display.max_columns', None)
pd.set_option('expand_frame_repr', False)
pd.set_option('display.float_format', lambda x: '%.5f' % x)

dataframe_control = pd.read_excel("data/facebook_ab_testing.xlsx", sheet_name="Control Group")
dataframe_test = pd.read_excel("data/facebook_ab_testing.xlsx", sheet_name="Test Group")

df_control = dataframe_control.copy()
df_test = dataframe_test.copy()

df_test.head()
df_test.dtypes
df_test.describe()
df_test.isnull().sum()

df_control.head()
df_control.dtypes
df_control.describe()
df_control.isnull().sum()

df_control["group"] = "control"
df_test["group"] = "test"
df = pd.concat([df_control, df_test], axis=0, ignore_index=True)
df.head()
df.tail()

## Hypotheses
## H0 : There is no statistically significant difference between the purchases of the control and test groups.
## H1 : There is a statistically significant difference between the purchases of the control and test groups
# Analysis Focus:
# The analysis will be conducted based on the Purchase metric.

df.groupby("group").agg({"Purchase" : "mean"})

## Assumption Checks for Hypothesis Testing
# Normality Assumption :

test_stat, pvalue = shapiro(df.loc[df["group"] == "test", "Purchase"])
print("Test_stats = %.4f, pvalue = %.4f" % (test_stat, pvalue))
# The p-value is 0.15; therefore, the null hypothesis cannot be rejected.
# The normality assumption is satisfied for the test group.

test_stat, pvalue = shapiro(df.loc[df["group"] == "control", "Purchase"])
print("Test_stats = %.4f, pvalue = %.4f" % (test_stat, pvalue))
# The control group also satisfies the normality assumption.

# Variance Homogeneity:

test_stat, pvalue = levene(df.loc[df["group"] == "test", "Purchase"],
                           df.loc[df["group"] == "control", "Purchase"])
print("Test_stats = %.4f, pvalue = %.4f" % (test_stat, pvalue))
# The variance homogeneity assumption is satisfied. Therefore, a parametric test can be applied.

test_stat, pvalue = ttest_ind(df.loc[df["group"] == "test", "Purchase"],
                              df.loc[df["group"] == "control", "Purchase"],
                              equal_var=True)
print("Test_stats = %.4f, pvalue = %.4f" % (test_stat, pvalue))

# The p-value is 0.34; therefore, the null hypothesis cannot be rejected.
# No statistically significant difference was observed between the groups in terms of purchases.
# However, other performance metrics can still be analyzed to gain further insights.
# Metrics such as click-through rate (CTR), engagement, revenue, and conversion rate
# can be evaluated to determine which strategy is more profitable.
# Since Facebook operates on a cost-per-click (CPC) model, analyzing click-related metrics
# may provide more actionable business insights.
