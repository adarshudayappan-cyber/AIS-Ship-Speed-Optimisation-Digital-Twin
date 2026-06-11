# AIS-Based Vessel Speed Optimisation Digital Twin

## Overview

This project develops a digital twin dashboard for analysing vessel speed optimisation using Automatic Identification System (AIS) data. The objective is to evaluate the trade-off between fuel consumption, greenhouse gas emissions, and voyage duration under different operating speeds.

The project uses historical AIS data from the container vessel **CSCL LONG BEACH** and provides an interactive Streamlit dashboard for scenario analysis.

## Project Objectives

* Analyse real vessel movement using AIS data.
* Calculate voyage distance and speed characteristics.
* Estimate relative fuel consumption using the cube-law relationship between vessel speed and fuel use.
* Estimate associated emissions.
* Evaluate slow steaming strategies.
* Quantify the trade-off between emission reduction and voyage delay.
* Develop an interactive decision-support dashboard.

## Data Used

The AIS dataset contains:

* MMSI
* Vessel Name
* Latitude
* Longitude
* Speed Over Ground (SOG)
* Course Over Ground (COG)
* Timestamp
* Vessel Type

## Methodology

### 1. Data Processing

* AIS records were cleaned and filtered.
* A vessel with sufficient movement records was selected.
* Position data were sorted chronologically.

### 2. Voyage Analysis

* Distance travelled was estimated from latitude and longitude coordinates.
* Average and maximum speeds were calculated.
* Speed anomalies were identified and filtered.

### 3. Fuel Consumption Model

Actual fuel consumption data were unavailable. Therefore, a relative fuel consumption index was developed using the cube-law relationship:

Fuel Consumption ∝ Speed³

This approach allows comparison of operational scenarios without requiring proprietary fuel data.

### 4. Emissions Estimation

Emissions were assumed to be proportional to fuel consumption and were represented using a relative emissions index.

### 5. Speed Optimisation

The dashboard evaluates alternative operating speeds and estimates:

* Fuel savings
* Emission reductions
* Additional voyage duration

## Dashboard Features

* Vessel information display
* Distance travelled calculation
* Average speed analysis
* Interactive speed optimisation slider
* Fuel savings estimation
* Emission reduction estimation
* Voyage delay estimation
* Scenario comparison table
* Route visualisation

## Key Findings

The analysis demonstrates that reducing vessel speed can significantly lower estimated fuel consumption and emissions. However, these benefits are accompanied by an increase in voyage duration, highlighting the operational trade-off associated with slow steaming.

## Limitations

* Actual fuel consumption data were unavailable.
* Emissions were estimated using a relative fuel index.
* Weather conditions, ocean currents, and vessel draft were not considered.
* Results are intended for comparative analysis rather than operational deployment.

## Technologies Used

* Python
* Pandas
* NumPy
* Streamlit

## Author

Adarsh Udayappan

MBA Sustainability Management

