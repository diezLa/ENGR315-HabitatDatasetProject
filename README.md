# ENGR315-HabitatDatasetProject
The GitHub Repository of our ENGR 315 Project concerning Endangered Animals.

Project Title: ENGR 315 (Computational Methods in Engineering) Semester Project
Team Name: The Brave Komodo Dragons
Team Members/Contributors: Breanna Yeboah, Kacy Peters, Destiny Jones

Objective:
The dataset chosen for this project centers around endangered animals. It is a list of 10,000 different animals and contains information about their name, class, remaining population in the wild, IUCN Red List status, geographical region, percentage of habitat loss, and their primary threats. Our goal is to use the dataset to analyze the information and explore if there are any potential connections between our variables.

Research Questions: 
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
1) The percentage of threats that aren't poaching/overhunting, invasive species, or pollutions is 49.51%, or around 50%. This makes sense when you consider that different environments and human behaviors that contribute to primary threats increase animal endangerment over time.
2) We got a p-value less than alpha, which rejected our null hypothesis. There is enough evidence to suggest that the estimated percentage of habitat loss for mammals is greater than 50%. This makes sense as habitat loss can result from other threats such as climate change, pollution, and invasive species. Our actual percentage of habitat loss for mammals ended up being 55.59%. 
3) We got a p-value greater than alpha, which failed to reject our null hypothesis. There is not enough evidence to suggest that there is an association between geographical region and primary threat factor. Instead, each region faces a similar level of primary threats, with no primary threats dominating a region.

*All plots and code snippets from the terminal are in the other .md file.

Conclusions:
Overall, our findings stress the importance how animal endangerment, and wildlife conservation as a whole, is an international issue. Thus, we hope that engineers, and individuals in general, use these findings to think about how their solutions and human behaviors can affect more than just their clients.

References/Source Files:
ifaw. (2025). Top 10 ecological issues affecting wildlife | IFAW. IFAW. https://www.ifaw.org/journal/10-ecological-issues-affecting-wildlife-today
National Wildlife Federation. (2019). Habitat loss. National Wildlife Federation. https://www.nwf.org/Educational-Resources/Wildlife-Guide/Threats-to-Wildlife/Habitat-Loss
The Expedition Project. (2023, October 20). What are the largest threats to wildlife. The Expedition Project. https://theexpeditionproject.com/what-are-the-largest-threats-to-wildlife/
Yenigella Gnandeep. (2026, September 28). Global endangered wildlife dataset. Kaggledatasets. https://www.kaggle.com/datasets/yenigellagnandeep/global-endangered-wildlife-dataset


