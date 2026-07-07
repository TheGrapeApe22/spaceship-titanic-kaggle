# My Attempt at Kaggle's Spaceship Titanic Competition
1. I chose the [Spaceship Titanic](https://www.kaggle.com/competitions/spaceship-titanic/data) dataset from Kaggle, which is a classification task to predict whether a character gets transported or not, given some interesting features like `HomePlanet`.
2. Exploratory data analysis is in `1_explore.ipynb`, showing graphs, correlations, and missing data. 
3. Data preparation is in the reformat function of `reformat.py`, which contains all the feature engineering and is applied before EDA. In `2_clean.ipynb`, I drop redundant columns and handle the missing values. That code gets exported to the reformat_clean function in `reformat.py`, so that it can later be applied to the submission data.
4. I trained a random forest classifier and a logistic regression classifier in `3_model.ipynb`.
5. I displayed classifications reports and graphed confusion matrices in both models, discovering that both had most scores around 80%.
6. I submitted the results from both models. My random forest model got a score of 46.4% (which is worse than random guessing? perhaps due to my fills of the missing data being somewhat arbitrary) but my logistic regression model got 79.3%, which is much more realistic.
7. Uploaded to Github ([link](https://github.com/TheGrapeApe22/spaceship-titanic-kaggle))