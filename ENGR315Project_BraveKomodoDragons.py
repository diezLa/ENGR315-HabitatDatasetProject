#import libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy
import scipy.stats as stats


#import scipy.stats
#you have to download the scipy library in order to use this library/some of my code. I downloaded it using pip install scipy in the terminal -Kacy

#in order to set everything up, I followed the set-up guide for Forsyth's repo 
#but changes it to this folder instead of the 315 one
#because the requirements.txt isnt in this repo, i individually installed the libraries needed




#set the file_path to the csv
file_path = 'Global_Endangered_Wildlife.csv'

#use pandas to create a dataframe from the csv
data = pd.read_csv(file_path)
df = pd.DataFrame(data)

#Question 1
#For all animal classes, what percent of primary threats are not poaching/overhunting, invasive species, 
#nor pollution? The Class and Primary_Threat variables will be the main potential elements analyzed to 
#answer this question. We will need the percentages of each threat for this question. Thus, we will need 
#to get a count of each individual threat category and then divide it by 10,000 since there are 10,000 
#animals in the dataset. To make things easier, we can filter out data that does not concern the Class 
#and Primary_Threat variables. For coding, NumPy can be used for the math and we can use lists and 
#conditional statements to ensure proper filtering. For visualization, we can make a pie chart for 
#easy viewing. From the results of this question, we plan to find the animals with the lowest populations.
#This can help us research which animals are in the most danger and actually find support with this from
#online sources

#create a dataframe to access the primary threat column
primary_threat = df["Primary_Threat"]

#find the counts and percent of each threat that is not poaching/overhunting, invasive species, nor pollution
climate_count = (primary_threat == "Climate Change").sum()
climate_percent = (climate_count / 10000) * 100

disease_count = (primary_threat == "Disease").sum()
disease_percent = (disease_count / 10000) * 100

habitat_count = (primary_threat == "Habitat Loss").sum()
habitat_percent = (habitat_count / 10000) * 100

#find the total threat percentage of not those three as well
sum_threat = climate_percent + disease_percent + habitat_percent

#print the individual and total threats of each threat
print("The percent of primary threats that are not Poaching/Overhunting, Invasive Species, or Pollution are:", 
      climate_percent, "% attributed to Climate Change,", disease_percent, "% attributed to Disease, and", 
      habitat_percent, "% attributed to Habitat Loss. The total sum of these threats is,", sum_threat, "%.")

#plot the data
threat_data = ['Climate Change', 'Disease', 'Habitat Loss', 'Total Threat Percent']
heights = [climate_percent, disease_percent, habitat_percent, sum_threat]
plot_threat_data = plt.bar(threat_data, heights)
plt.bar_label(plot_threat_data, padding = 3)
plt.title("Primary Threat Percentages of Climate Change, Disease, and Habitat Loss")
plt.xlabel("Primary Threats")
plt.ylabel("Percent (%)")
plt.show()

#analyze low population of animals


#Question 2
#Is the estimated percentage of historical natural habitat loss for mammals greater than or equal to 50%? 
#The Class, Habitat_Loss_Percentage, and Estimated_Wild_Population will be the main potential elements 
#analyzed to answer this question. We will need to filter the other classes out to only have mammal data. 
#After, we can use scipy.stats to find our sample mean, standard deviation, sample, size, and test statistic. 
#We can then run a One-Sample T-Test to compare our P-value to our alpha. For visualization, a box and whisker
#plot may be the best option, as it'll show the spread of the data.

#first we will filter the data to only include mammals
mammal_data = df[df["Class"] == "Mammal"]

#we can use scipy.stats to find our sample mean, standard deviation, sample size, and test statistic

sample_mean = np.mean(mammal_data["Habitat_Loss_Percentage"])
sample_std = np.std(mammal_data["Habitat_Loss_Percentage"], ddof=1)
t_statistic = (sample_mean - 50) / (sample_std / np.sqrt(len(mammal_data)))

#cleaning the missing data in the Habitat_Loss_Percentage column
mammal_clean_data = pd.to_numeric(
    mammal_data["Habitat_Loss_Percentage"].astype(str).str.replace('%', '', regex=False), 
    errors='coerce'
    ).dropna()
alpha = 0.05
(t_statistic, p_value) = scipy.stats.ttest_1samp(mammal_clean_data, popmean=50, alternative='greater')
print(f"t-statistic: {t_statistic}, p-value: {p_value}")

if p_value < alpha:
    print("Reject the null hypothesis. The estimated percentage of historical natural habitat loss for mammals is greater than or equal to 50%.")
else:
    print("Fail to reject null hypothesis. The estimated percentage of historical natural habitat loss for mammals is less than 50%.")

print("The average habitat loss percentage for mammals is", sample_mean)


plt.figure(figsize=(8, 6))
plt.hist(mammal_clean_data, bins=20, edgecolor='black', color='green')
plt.title("Distribution of Habitat Loss Percentage for Mammals")
plt.ylabel("Frequency")
plt.xlabel("Habitat Loss Percentage")
plt.show()

plt.figure(figsize=(8, 6))
plt.boxplot(mammal_clean_data, vert=False)
plt.title("Box and Whisker Plot of Habitat Loss Percentage for Mammals")
plt.xlabel("Habitat Loss Percentage")
plt.ylabel("Mammals")
plt.show()





#Question 3
#Is there an association between geographical region and primary threat factor? The Primary_Region and 
#Primary_Threat will be the main potential elements analyzed to answer this question. We will need to filter
#to focus on the Primary_Region and Primary_Threat variables. We can use scipy.stats to find our observed and
#expected values and run a Chi-Square Test of Independence. For visualization, a grouped bar chart is going 
#to be the best option, as it will show the both the regions and their associated threats, as well as the 
#count of species on the y-axis.

#import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import chi2_contingency
import seaborn as sns

# 1. Load data and filter to the relevant variables (dropping missing values)

# Load data and filter to the relevant variables (dropping missing values)
df = pd.read_csv("Global_Endangered_Wildlife.csv")[
    ["Primary_Region", "Primary_Threat"]
].dropna()

# Create contingency table (observed frequencies)
contingency_table = pd.crosstab(df["Primary_Region"], df["Primary_Threat"])

# Run Chi-Square Test of Independence
chi2, p_val, dof, expected = stats.chi2_contingency(contingency_table)
expected_df = pd.DataFrame(
    expected, index=contingency_table.index, columns=contingency_table.columns
)

print("Observed Counts:\n", contingency_table, "\n")
print("Expected Counts:\n", expected_df.round(2), "\n")
print(f"Chi-Square Statistic: {chi2:.4f}")
print(f"Degrees of Freedom: {dof}")
print(f"P-value: {p_val:.4e}")

if p_val < 0.05:
  print(
      "Result: Significant association between Primary_Region and"
      " Primary_Threat (p < 0.05)."
  )
else:
  print(
      "Result: No significant association between Primary_Region and"
      " Primary_Threat (p >= 0.05)."
  )

# Grouped bar chart of species counts by region and primary threat
plt.figure(figsize=(12, 6))
sns.countplot(data=df, x="Primary_Region", hue="Primary_Threat")

plt.title("Species Count by Geographical Region and Primary Threat")
plt.xlabel("Primary Region")
plt.ylabel("Count of Species")
plt.xticks(rotation=45, ha="right")
plt.legend(title="Primary Threat", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.show()