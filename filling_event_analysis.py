# === Portfolio Project: Pressure Ramp & Temperature Response Analysis ===
# Creates an engineering-style analysis of a "filling event":
# - reads Excel log data
# - checks pressure ramp (dP/dt)
# - estimates transferred mass by integrating mass flow
# - plots pressure, temperature, flow, and valve command
# - flags potential anomalies (ramp too fast / temp spike)
# - exports plots + a short summary report for Word

import pandas as pd
import matplotlib.pyplot as plt
from google.colab import files

# 1) Upload Excel file
print("Upload filling_event_data.xlsx")
uploaded = files.upload()
input_filename = list(uploaded.keys())[0]
print("Using:", input_filename)

# 2) Read + validate
df = pd.read_excel(input_filename)
required = ["time_s","pressure_bar","temp_C","mass_flow_gps","valve_cmd_pct"]
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns: {missing}. Found: {list(df.columns)}")

df = df.sort_values("time_s").reset_index(drop=True)

# 3) Basic derived metrics
# Compute time delta (s)
df["dt_s"] = df["time_s"].diff()
df.loc[0, "dt_s"] = df["dt_s"].iloc[1] if len(df) > 1 else 0

# Pressure ramp: dP/dt (bar/s)
df["dP_dt_barps"] = df["pressure_bar"].diff() / df["dt_s"]
df.loc[0, "dP_dt_barps"] = 0

# Temperature rate: dT/dt (C/s)
df["dT_dt_Cps"] = df["temp_C"].diff() / df["dt_s"]
df.loc[0, "dT_dt_Cps"] = 0

# Total transferred mass (g) by integrating mass flow (g/s)
df["mass_g"] = (df["mass_flow_gps"] * df["dt_s"]).cumsum()
total_mass_g = float(df["mass_g"].iloc[-1])

# 4) Simple anomaly rules (tunable thresholds)
# These are illustrative thresholds for portfolio purposes.
ramp_threshold_barps = 0.08     # pressure ramp too fast if above this
temp_spike_Cps = 0.05           # temperature spike if above this

df["ramp_anomaly"] = df["dP_dt_barps"] > ramp_threshold_barps
df["temp_anomaly"] = df["dT_dt_Cps"] > temp_spike_Cps

# 5) Summary stats
summary_lines = [
    "Filling Event Summary",
    "---------------------",
    f"Samples: {len(df)}",
    f"Time range (s): {df['time_s'].min()} to {df['time_s'].max()}",
    f"Start pressure (bar): {df['pressure_bar'].iloc[0]:.2f}",
    f"End pressure (bar):   {df['pressure_bar'].iloc[-1]:.2f}",
    f"Max pressure ramp (bar/s): {df['dP_dt_barps'].max():.3f}",
    f"Start temp (C): {df['temp_C'].iloc[0]:.2f}",
    f"End temp (C):   {df['temp_C'].iloc[-1]:.2f}",
    f"Max dT/dt (C/s): {df['dT_dt_Cps'].max():.3f}",
    f"Total transferred mass (g): {total_mass_g:.1f}",
    "",
    f"Ramp anomalies (> {ramp_threshold_barps} bar/s): {int(df['ramp_anomaly'].sum())}",
    f"Temp spike anomalies (> {temp_spike_Cps} C/s): {int(df['temp_anomaly'].sum())}",
]

print("\n".join(summary_lines))

with open("filling_event_summary.txt", "w") as f:
    f.write("\n".join(summary_lines))

# 6) Plots (engineering-style)
# Plot 1: Pressure
plt.figure(figsize=(9,4))
plt.plot(df["time_s"], df["pressure_bar"], marker="o")
plt.grid(True)
plt.xlabel("Time (s)")
plt.ylabel("Pressure (bar)")
plt.title("Pressure Profile During Filling Event")
plt.tight_layout()
plt.savefig("pressure_profile.png", dpi=300)
plt.show()

# Plot 2: Pressure ramp (dP/dt) with anomalies highlighted
plt.figure(figsize=(9,4))
plt.plot(df["time_s"], df["dP_dt_barps"], marker="o", label="dP/dt (bar/s)")
an_r = df[df["ramp_anomaly"]]
plt.scatter(an_r["time_s"], an_r["dP_dt_barps"], s=90, label="Ramp anomaly")
plt.grid(True)
plt.xlabel("Time (s)")
plt.ylabel("dP/dt (bar/s)")
plt.title("Pressure Ramp Rate (dP/dt)")
plt.legend()
plt.tight_layout()
plt.savefig("pressure_ramp_rate.png", dpi=300)
plt.show()

# Plot 3: Temperature
plt.figure(figsize=(9,4))
plt.plot(df["time_s"], df["temp_C"], marker="o")
plt.grid(True)
plt.xlabel("Time (s)")
plt.ylabel("Temperature (°C)")
plt.title("Temperature Response During Filling Event")
plt.tight_layout()
plt.savefig("temperature_profile.png", dpi=300)
plt.show()

# Plot 4: Mass flow + valve command
plt.figure(figsize=(9,4))
plt.plot(df["time_s"], df["mass_flow_gps"], marker="o", label="Mass flow (g/s)")
plt.plot(df["time_s"], df["valve_cmd_pct"], marker="o", label="Valve command (%)")
plt.grid(True)
plt.xlabel("Time (s)")
plt.title("Mass Flow and Valve Command")
plt.legend()
plt.tight_layout()
plt.savefig("flow_and_valve.png", dpi=300)
plt.show()

# Plot 5: Cumulative transferred mass
plt.figure(figsize=(9,4))
plt.plot(df["time_s"], df["mass_g"], marker="o")
plt.grid(True)
plt.xlabel("Time (s)")
plt.ylabel("Cumulative mass transferred (g)")
plt.title("Estimated Transferred Mass (Integrated Mass Flow)")
plt.tight_layout()
plt.savefig("cumulative_mass.png", dpi=300)
plt.show()

# 7) Download outputs
outputs = [
    "filling_event_summary.txt",
    "pressure_profile.png",
    "pressure_ramp_rate.png",
    "temperature_profile.png",
    "flow_and_valve.png",
    "cumulative_mass.png",
]
for fn in outputs:
    files.download(fn)

print("\nDone.")
