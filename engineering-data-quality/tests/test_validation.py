import pandas as pd
from src.validate_engineering_data import validate_dataframe


def test_valid_data_passes():
    frame=pd.DataFrame({"record_id":["a","b"],"flight_cycle":[1,2],"egt_c":[600,610],"oil_pressure_psi":[50,49],"vibration_mm_s":[2.1,2.2]})
    report=validate_dataframe(frame)
    assert (report.status=="PASS").all()


def test_duplicate_ids_fail():
    frame=pd.DataFrame({"record_id":["a","a"],"flight_cycle":[1,2],"egt_c":[600,610],"oil_pressure_psi":[50,49],"vibration_mm_s":[2.1,2.2]})
    report=validate_dataframe(frame)
    row=report[report.check=="duplicate_record_id"].iloc[0]
    assert row.status=="FAIL"


def test_missing_column_is_reported():
    frame=pd.DataFrame({"record_id":["a"]})
    report=validate_dataframe(frame)
    assert (report.status=="FAIL").any()
