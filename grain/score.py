from sklearn.metrics import accuracy_score,confusion_matrix,f1_score,log_loss
from .sets import set_metrics


def score(p,y,threshold):
    pred=p.argmax(1)
    return dict(accuracy=float(accuracy_score(y,pred)),macro_f1=float(f1_score(y,pred,average='macro')),
        log_loss=float(log_loss(y,p)),confusion=confusion_matrix(y,pred).tolist(),
        sets=set_metrics(p,y,threshold))
