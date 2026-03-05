# Process Filling Data Analysis

Engineering analysis of a simulated process filling event using Python.  
The project demonstrates how time-series process data can be analyzed to understand system behavior during a pressurization or filling operation.

The analysis focuses on pressure ramp behavior, temperature response, and mass flow trends during a simulated filling sequence.

---

## Overview

In many industrial systems, filling or pressurization events must be carefully monitored to ensure safe and efficient operation. Rapid pressure increases, unexpected temperature responses, or abnormal flow behavior may indicate operational issues.

This project analyzes a simulated dataset representing a process filling event. The goal is to demonstrate a simple workflow for analyzing time-series process data using Python.

---

## Input Data

The dataset represents a simplified process filling event and includes the following signals:

| Variable | Description | Unit |
|--------|--------|--------|
| time_s | Time since start of filling event | seconds |
| pressure_bar | System pressure during filling | bar |
| temp_C | Process temperature response | °C |
| mass_flow_gps | Mass flow entering the system | g/s |
| valve_cmd_pct | Valve command position | % |

The dataset is synthetic but designed to resemble typical industrial sensor data.

---

## Analysis Performed

The Python script performs the following analysis steps:

1. Import time-series data from Excel
2. Compute pressure ramp rate (dP/dt)
3. Estimate total transferred mass using mass flow integration
4. Identify potential anomalies in pressure ramp or temperature behavior
5. Generate visualizations for engineering interpretation

---

## Example Visualizations

### Pressure Profile

Shows the system pressure increase during the filling event.

![Pressure Profile](pressure_profile.png)

---

### Pressure Ramp Rate

Calculated pressure ramp rate (dP/dt), which is often monitored in pressurized systems.

![Pressure Ramp Rate](pressure_ramp_rate.png)

---

### Temperature Response

Temperature response during the filling sequence, influenced by compression and heat transfer.

![Temperature Response](temperature_profile.png)

---

### Mass Flow and Valve Command

Relationship between commanded valve position and resulting mass flow.

![Mass Flow and Valve Command](flow_and_valve.png)

---

### Cumulative Transferred Mass

Estimated transferred mass calculated by integrating the mass flow signal.

![Transferred Mass](cumulative_mass.png)

---

## Technologies Used

- Python
- Pandas
- Matplotlib
- Excel (data input)
- Google Colab

---

## Potential Applications

The workflow demonstrated in this project can be applied to:

- Industrial process monitoring
- Hydrogen or gas system filling analysis
- Sensor data validation
- Engineering test data analysis
- Operational diagnostics

---

## Disclaimer

The dataset used in this project is synthetic and created for demonstration purposes.  
It does not represent any real industrial system or operational data.

---

## Author

EngineeringMoa
