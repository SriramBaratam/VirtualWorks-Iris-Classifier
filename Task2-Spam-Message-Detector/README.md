# Spam Message Detector (Text Classification)

## Project Overview
This project classifies SMS messages as spam or ham (not spam) using Natural Language Processing and machine learning.

## Dataset
- **Name:** UCI SMS Spam Collection
- **Source:** UCI Machine Learning Repository
- **URL:** https://archive.ics.uci.edu/dataset/228/sms+spam+collection
- The notebook downloads the public dataset directly from UCI.

## Technologies
Python, Pandas, Matplotlib, Seaborn, Scikit-learn, TF-IDF.

## Workflow
1. Load and inspect the SMS dataset.
2. Clean text by lowercasing and removing punctuation and URLs.
3. Explore common words in ham and spam messages.
4. Split the dataset into training and testing sets using stratification.
5. Fit TF-IDF on training text only and transform the test text.
6. Train Multinomial Naive Bayes and Logistic Regression.
7. Compare spam precision, recall and F1-score.
8. Review five misclassified messages and explain the error type.
9. Test a `predict(message)` function on three self-written messages.

## Results
Run the notebook to generate the actual metrics and confusion matrices. Results are intentionally not hardcoded.

## Notebook
Upload `VirtualWorks_Spam_Message_Detector.ipynb` into this folder after downloading it from the conversation and committing it to GitHub.

## Run
Open the notebook in Google Colab, run all cells from top to bottom, and check the generated metrics and error examples.
