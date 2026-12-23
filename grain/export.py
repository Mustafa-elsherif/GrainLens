from .geometry import COLUMNS,RATIOS
from .data import CLASSES


def portable(pipe,shape_only,threshold):
    scaler,mlp=pipe
    return dict(classes=CLASSES,inputs=COLUMNS,features=RATIOS+([] if shape_only else COLUMNS[:5]),
                center=scaler.mean_.tolist(),std=scaler.scale_.tolist(),threshold=threshold,
                layers=[dict(w=w.tolist(),b=b.tolist()) for w,b in zip(mlp.coefs_,mlp.intercepts_,strict=True)])
