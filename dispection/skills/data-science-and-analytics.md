# Data Science and Analytics

## Overview
Data science and analytics involve extracting insights from structured and unstructured data using statistical methods, machine learning, and visualization. The field covers data collection, cleaning, exploration, modeling, and deployment of data-driven products.

## Core Concepts
- **Statistics**: Descriptive stats (mean, median, mode, variance, correlation), inferential stats (hypothesis testing, confidence intervals), probability distributions.
- **Data Wrangling**: Cleaning missing values, handling outliers, normalization, encoding categorical variables, pivoting/reshaping.
- **Exploratory Data Analysis (EDA)**: Visualization (histograms, box plots, scatter plots, heatmaps), correlation matrices, dimensionality reduction (PCA, t-SNE).
- **Machine Learning Supervised**: Regression, classification, decision trees, random forests, gradient boosting, SVM, k-NN.
- **Machine Learning Unsupervised**: Clustering (k-means, hierarchical), dimensionality reduction, anomaly detection.
- **Time Series**: Decomposition, ARIMA, Prophet, seasonal decomposition, forecasting.
- **Evaluation Metrics**: Accuracy, precision, recall, F1-score, ROC-AUC, RMSE, R², MAPE.

## Essential Tools & Technologies
- **Languages**: Python (pandas, NumPy, scikit-learn, statsmodels), R (tidyverse, caret, data.table), SQL.
- **Jupyter/Notebooks**: Interactive exploration, reporting.
- **Visualization**: Matplotlib, Seaborn, Plotly, Bokeh, Tableau, Power BI, Google Data Studio.
- **Big Data**: Apache Spark, Dask, Hadoop, PySpark, Spark MLlib.
- **Version Control & Experiments**: DVC, MLflow, Weights & Biases, Kubeflow.
- **SQL Databases**: PostgreSQL, MySQL, SQLite for data extraction.

## Best Practices
- Document every step of the data pipeline: source, transformations, assumptions.
- Use train/validation/test splits; avoid data leakage.
- Validate models on unseen data; prefer cross-validation.
- Handle class imbalance with resampling, SMOTE, or appropriate metrics.
- Automate repetitive tasks: data cleaning scripts, feature engineering pipelines.
- Secure sensitive data; anonymize PII before analysis.

## Common Patterns & Architectures
- **CRISP-DM (Cross-Industry Standard Process for Data Mining)**: Business understanding, data understanding, data preparation, modeling, evaluation, deployment.
- **KDD (Knowledge Discovery in Databases)**: Similar lifecycle focusing on extracting usable knowledge.
- **Feature Pipeline**: Feature store concepts (Feast, custom pipelines) for reuse.
- **Model Monitoring**: Drift detection, performance degradation, retraining triggers.
- **A/B Testing Framework**: Randomized experiments, statistical significance testing.

## Learning Resources
- **Coursera/edX**: "Data Science Specialization" (Johns Hopkins), "MicroMasters in Data Science".
- **Kaggle**: Datasets, notebooks, courses, competitions.
- **DataCamp**: Interactive Python/R courses.
- **Fast.ai**: Practical deep learning for coders.
- **Scott Morton's "Python for Data Analysis"**: Book and video series.

## Agent Workflow Guidelines
1. **Define problem and success metrics**: Business goal, KPI, acceptable error tolerance.
2. **Ingest and explore data**: SQL queries, data dictionary, EDA notebook.
3. **Preprocess data**: Missing value strategy, feature encoding, scaling, dimensionality reduction.
4. **Select and train models**: Baseline models first, then iteratively improve with feature engineering and hyperparameter tuning.
5. **Evaluate and compare**: Use appropriate metrics; generate confusion matrices, ROC curves.
6. **Persist model**: Serialize (pickle, joblib, ONNX, PMML); register in model registry.
7. **Deploy as API or batch job**: FastAPI/Flask, Sagemaker, Vertex AI, Docker container.
8. **Monitor in production**: Set up alerts for prediction drift, latency, error rates.

## Do's and Don'ts
- ✅ Do perform thorough EDA before model selection; patterns often suggest appropriate algorithms.
- ✅ Do use version control for data and models (DVC, MLflow).
- ❌ Don't train on entire dataset without holdout split; guarantees overfitting.
- ❌ Don't ignore feature interpretability; stakeholders need to understand decisions.