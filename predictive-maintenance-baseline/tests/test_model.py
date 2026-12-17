import pandas as pd
from src.train_baseline import FEATURES, TARGET, build_model, evaluate_model


def test_model_trains_and_returns_metrics():
    rows=[]
    for i in range(40):
        flag=int(i>=20)
        rows.append({"cycle":i+1,"temperature_c":620+i*2,"pressure_psi":55-i*.2,"vibration_mm_s":1.5+i*.1,"load_pct":60+i,"inspection_flag":flag})
    df=pd.DataFrame(rows)
    model=build_model()
    metrics=evaluate_model(model,df[FEATURES],df[TARGET])
    assert 0 <= metrics["accuracy"] <= 1
    assert "f1" in metrics
