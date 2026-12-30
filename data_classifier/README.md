# Data Classifier: Lecture 11 project

The project works. Your job is to add five features.
Search the code for `TASK 1` to `TASK 5`. Write your code between START and END.

| Task | File |
|---|---|
| 1 Title and your name | `app.py`, `utils.py` |
| 2 New model | `pages/2_Train_Models.py` |
| 3 New chart | `pages/1_Explore_Data.py` |
| 4 Prediction history | `pages/3_Predict.py` |
| 5 Report page | `pages/5_Report.py` |

## Dataset

The dataset is in the `data` folder: `iris.csv` (150 rows, 3 classes) and `wine.csv` (178 rows, 3 classes).
Source: UCI Machine Learning Repository, exported from scikit-learn.

## Run it

Open Anaconda Prompt, go to this folder, then run:

    python -m pip install -r requirements.txt
    python -m streamlit run app.py
