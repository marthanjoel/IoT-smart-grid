# Project Title: IoT Smart Grid Simulator

## Objective
This project simulates an IoT-enabled smart grid system over a 24-hour period.  
> Example: Models interactions between solar panels, battery storage, EV chargers, and smart meters to help test energy management strategies and visualize grid performance.

---

## Tools & Technologies
- **Programming Language:** Python 3.8+  
- **Frameworks / GUI:** Tkinter (GUI wrapper), Matplotlib (plots)  
- **Dependencies:** numpy, matplotlib, pyyaml  
- **Simulator Modules:** `devices.py`, `simulation.py`, `plotting.py`, `main.py`  

---

## Setup Instructions

### 1. Clone the Repository
bash
git clone https://github.com/username/IoT-Simulator-for-Smart-Grids.git
cd IoT-Simulator-for-Smart-Grids
2. Create Virtual Environment (optional)
bash
Copy code
python3 -m venv venv
source venv/bin/activate
3. Install Dependencies
bash
Copy code
pip install -r requirements.txt
4. Run the Tkinter GUI
bash
Copy code
python3 smart_grid_gui.py
Click Run Simulation to execute the simulation.

A popup will appear when it finishes.

Plots are saved in the working directory.

Simulation Details
Components Modeled:

SolarPanel (6 kW)

BatteryStorage (50 kWh, 95% efficiency)

EVCharger (7.4 kW, active 12:00–14:00)

SmartMeter (tracks consumption)

Simulation Logic:

Runs hourly updates for loads, generation, EV charging, and battery SOC.

Uses sinusoidal base load profile with evening peak and ±20% randomness.

Plots Generated:

Grid Load vs. Renewable Generation

Renewable Generation vs. Battery SOC

Battery SOC Over Time

EV Energy Delivered


--
Screenshots
1 <img width="1366" height="768" alt="Screenshot from 2025-09-18 14-17-20" src="https://github.com/user-attachments/assets/d16f36d2-9800-42b4-9bf5-cee69a17d1d7" />

2  img width="1366" height="768" alt="Screenshot from 2025-09-18 14-18-31" src="https://github.com/user-attachments/assets/d67303a8-7fc4-46ea-8bbb-2853bdcf2d5f" />

---
##Observations
Mid-day solar peaks align with highest generation.

Battery under-utilized; higher solar input or grid backup needed.

Evening loads exceed stored energy, stressing grid.


---
##Future Improvements
Integrate real-time IoT devices for live simulation.

Display plots directly inside Tkinter GUI.

Add cloud logging and alerts for grid stress.

Expand device models and load profiles for more realism.


--
##Project Structure
css
Copy code
iot-simulator-smart-grids/
├── devices.py
├── simulation.py
├── plotting.py
├── main.py
├── simulation_config.yaml
├── smart_grid_gui.py
└── README.md
