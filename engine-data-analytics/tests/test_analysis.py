import pandas as pd
import pytest
from src.analyze_engine_data import analyze, load_data


def sample_frame():
    return pd.DataFrame({
        "flight_cycle":[1,2,3],
        "engine_hours":[10,20,30],
        "ambient_temp_c":[20,21,22],
        "fan_speed_rpm":[1000,1010,1020],
        "fuel_flow_kg_hr":[500,510,520],
        "egt_c":[650,710,680],
        "oil_pressure_psi":[50,45,30],
        "vibration_mm_s":[2,3,5],
    })


def test_analyze_adds_flags_and_rolling_metrics():
    result=analyze(sample_frame())
    assert result.loc[1,"egt_high_demo"]
    assert result.loc[2,"oil_pressure_low_demo"]
    assert result.loc[2,"vibration_high_demo"]
    assert result.loc[2,"demo_flag_count"] == 2
    assert "egt_rolling_mean" in result


def test_load_data_rejects_missing_columns(tmp_path):
    path=tmp_path/"bad.csv"
    pd.DataFrame({"flight_cycle":[1]}).to_csv(path,index=False)
    with pytest.raises(ValueError,match="Missing required columns"):
        load_data(path)


def test_load_data_rejects_invalid_numeric(tmp_path):
    frame=sample_frame()
    # Use object dtype so this test exercises CSV input validation rather than
    # pandas' in-memory assignment rules for numeric columns.
    frame["egt_c"] = frame["egt_c"].astype("object")
    frame.loc[0,"egt_c"]="bad"
    path=tmp_path/"bad.csv"
    frame.to_csv(path,index=False)
    with pytest.raises(ValueError,match="non-numeric"):
        load_data(path)


def test_load_data_sorts_cycles(tmp_path):
    frame=sample_frame().iloc[::-1]
    path=tmp_path/"data.csv"
    frame.to_csv(path,index=False)
    assert load_data(path)["flight_cycle"].tolist()==[1,2,3]
