import pandas as pd
import autogluon
from autogluon.core.metrics import make_scorer
from autogluon.tabular import TabularPredictor
import sklearn

data = pd.read_csv('https://raw.githubusercontent.com/alcpayasli/datasets/refs/heads/main/heart_failure_clinical_records_dataset.csv')

# regulate columns
binary_mappings = {
    'anaemia': {0: 'No', 1: 'Yes'},
    'diabetes': {0: 'No', 1: 'Yes'},
    'high_blood_pressure': {0: 'No', 1: 'Yes'},
    'sex': {0: 'Female', 1: 'Male'},
    'smoking': {0: 'No', 1: 'Yes'},
    'DEATH_EVENT': {0: 'Alive', 1: 'Dead'}
}
for column, mapping in binary_mappings.items():
    data[column] = data[column].map(mapping)
data.columns = [''.join(word.capitalize() for word in col.split('_')) for col in data.columns]

# define roc_auc metric
ag_roc_auc_scorer = make_scorer(name='roc_auc',
                                score_func=sklearn.metrics.roc_auc_score,
                                optimum=1,
                                greater_is_better=True,
                                needs_threshold=True)
predictor = TabularPredictor(label="DeathEvent",
                             path = "model/autogluon_models",
                             eval_metric=ag_roc_auc_scorer)
predictor.fit(data,  presets='best_quality')


# predict
sample_df = data.sample(1, random_state=0)
print("Sample:", sample_df)
print("\nPredict:", predictor.predict(sample_df).iloc[0])
