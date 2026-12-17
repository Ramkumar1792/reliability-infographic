"""Optional interactive dashboard for the synthetic engine-data example."""
from pathlib import Path
import streamlit as st
import matplotlib.pyplot as plt
from src.analyze_engine_data import load_data, analyze, DEMO_LIMITS

ROOT=Path(__file__).resolve().parent
st.set_page_config(page_title="Synthetic Engine Data Explorer",layout="wide")
st.title("Engine Data Explorer")
st.warning("Synthetic training data only. Demo flags are not OEM limits, maintenance criteria or dispatch guidance.")
data=analyze(load_data(ROOT/"data"/"sample_engine_data.csv"))
minimum,maximum=int(data.flight_cycle.min()),int(data.flight_cycle.max())
cycle_range=st.slider("Flight-cycle range",minimum,maximum,(minimum,maximum))
view=data[data.flight_cycle.between(*cycle_range)]
a,b,c=st.columns(3)
a.metric("Samples in view",len(view))
b.metric("Demo-flagged samples",int((view.demo_flag_count>0).sum()))
c.metric("Mean EGT",f"{view.egt_c.mean():.1f} °C" if len(view) else "—")
st.subheader("Parameter trends")
parameter=st.selectbox("Select parameter",["egt_c","oil_pressure_psi","vibration_mm_s"])
labels={"egt_c":"EGT (°C)","oil_pressure_psi":"Oil pressure (psi)","vibration_mm_s":"Vibration (mm/s)"}
fig,ax=plt.subplots(figsize=(11,4))
ax.plot(view.flight_cycle,view[parameter],marker="o",label=labels[parameter])
if parameter in DEMO_LIMITS:
    ax.axhline(DEMO_LIMITS[parameter],linestyle="--",label="Illustrative demo threshold")
ax.set_xlabel("Sample flight cycle"); ax.set_ylabel(labels[parameter]); ax.grid(alpha=.25); ax.legend()
st.pyplot(fig); plt.close(fig)
st.subheader("Records for review")
st.dataframe(view[view.demo_flag_count>0],use_container_width=True)
st.download_button("Download filtered CSV",view.to_csv(index=False).encode(), "engine_analysis_filtered.csv","text/csv")
st.caption("This dashboard is an educational visualization, not an engine diagnostic or maintenance decision tool.")
