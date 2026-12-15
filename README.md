# ENGR315-HabitatDatasetProject
The GitHub Repository of our ENGR 315 Project concerning Endangered Animals.

Project Title: ENGR 315 (Computational Methods in Engineering) Semester Project
Team Name: The Brave Komodo Dragons
Team Members/Contributors: Breanna Yeboah, Kacy Peters, Destiny Jones

Objective:
The dataset chosen for this project centers around endangered animals. It is a list of 10,000 different animals and contains information about their name, class, remaining population in the wild, IUCN Red List status, geographical region, percentage of habitat loss, and their primary threats. Our goal is to use the dataset to analyze the information and explore if there are any potential connections between our variables.

We will ask the following questions: 
1) For all animal classes, what percent of primary threats are not poaching/overhunting, invasive species, nor habitat loss?
2) Is the estimated percentage of historical natural habitat loss for mammals greater than or equal to 50%?
3) Is there an association between geographical region and primary threat factor?

Implementation Details:
1) For all animal classes, what percent of primary threats are not poaching/overhunting, invasive species, nor pollution?
The Primary_Threat variable was analyzed to answer this question. Pandas was used to get a count of each individual threat category (climate change, disease, and habitat loss), and that count was divided by 10,000 since there are 10,000 animals in the dataset. The results were plotted in a bar graph and further analysis was conducted using a pie chart.

2) Is the estimated percentage of habitat loss for mammals greater than or equal to 50%?
The Class, Habitat_Loss_Percentage, and Estimated_Wild_Population variables were analyzed to answer this question. The other classes were filtered out using pandas to only have mammal data. After, scipy.stats was used to find our sample mean, standard deviation, and test statistic. A One-Sample T-Test was run to compare our p-value to our alpha. For visualization, a histogram and a box and whisker plot may be the best option, as both show the spread of the data. 

3) Is there an association between geographical region and primary threat factor?
The Primary_Region and Primary_Threat were the variables analyzed to answer this question. Pandas was used to focus on the Primary_Region and Primary_Threat variables. The scipy.stats library and a contingency tables were used to find our observed and expected values and run a Chi-Square Test of Independence. For visualization, a grouped bar chart is thee best option, as it shows the both the regions and their associated threats, as well as the count of species on the y-axis.

Results:
1) The percentage of threats that aren't poaching/overhunting, pollution, or invasive species is 49.51%, or around 50%.
2) The estimated percentage of habitat loss for mammals is greater than 50%.
3) There is no association between geographical region and primary threat factor.
*All plots and code snippets are in the other .md file.

Conclusions:

Actions to be tested:

References/Source Files:
Kaggle Dataset: https://www.kaggle.com/datasets/yenigellagnandeep/global-endangered-wildlife-dataset
