from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def estimators():
    return {
        'prior':DummyClassifier(strategy='prior'),
        'logit':make_pipeline(StandardScaler(),LogisticRegression(max_iter=1200,C=2)),
        'boost':HistGradientBoostingClassifier(max_iter=100,max_leaf_nodes=15,random_state=92),
        'neural':make_pipeline(StandardScaler(),MLPClassifier(hidden_layer_sizes=(48,24),
            learning_rate_init=.002,batch_size=128,random_state=92,early_stopping=True,
            validation_fraction=.12,n_iter_no_change=15,max_iter=180))
    }
