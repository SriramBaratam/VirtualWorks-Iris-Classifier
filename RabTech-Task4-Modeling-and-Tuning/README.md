# Task 04 — Supervised Classification / Modeling & Tuning

**Author:** Sriram Baratam  
**Dataset:** Wisconsin Breast Cancer Diagnostic dataset from scikit-learn

## Notebook
- `Task4_Supervised_Modeling_and_Tuning.ipynb`

## Included
- Four distinct classifiers: Logistic Regression, Random Forest, Extra Trees and Gradient Boosting
- Hyperparameter optimisation with GridSearchCV and stratified 5-fold cross-validation
- Precision, recall, F1, accuracy and ROC-AUC comparison
- ROC curves and champion confusion matrix
- Champion selection based on mean training cross-validation ROC-AUC
- Joblib serialization and reload check for the complete fitted pipeline

## Open in Google Colab
[Open Task 04 notebook in Colab](https://colab.research.google.com/github/SriramBaratam/VirtualWorks-Iris-Classifier/blob/main/RabTech-Task4-Modeling-and-Tuning/Task4_Supervised_Modeling_and_Tuning.ipynb)

## Important
Run all notebook cells. The final cell creates `task4_champion_model.joblib` in the Colab session. Download it and add it to this folder in GitHub if RabTech requires the serialized model file as part of the public proof.

Educational use only. This dataset and model are not for clinical diagnosis or treatment.
