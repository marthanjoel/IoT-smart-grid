Project Title: IoT Smart Grid Simulator
Objective

This project simulates an IoT-enabled smart grid system over a 24-hour period. It models interactions between solar panels, battery storage, electric vehicle (EV) chargers, and smart meters to help test energy management strategies and visualize grid performance.

Tools & Technologies

Programming Language: Python 3.8+

Frameworks: PyYAML (for configuration), Matplotlib (for visualization)

Simulator: Custom Python-based simulation

Dependencies: Listed in requirements.txt

Setup Instructions
1. Clone the Repository
git clone https://github.com/marthanjoel/IoT-smart-grid.git
cd IoT-smart-grid

2. Create Virtual Environment
python3 -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`

3. Install Dependencies
pip install -r requirements.txt

4. Run the Simulation
python main.py

Simulation Details

Duration: 24 hours

Sensor Emulated: Sinusoidal load profile with evening peak (18–21h)

Actuators Emulated:

Solar Panel: 6 kW capacity

Battery Storage: 50 kWh capacity, 95% efficiency

EV Charger: 7.4 kW, active 12:00–14:00

Trigger Logic:

Solar generation varies between 80–120% of capacity

Battery discharges when load exceeds generation

EV charging occurs during specified window

Visualizations

Upon running the simulation, the following plots are generated:

Grid Load vs. Renewable Generation: Shows the balance between grid demand and renewable energy supply.

Renewable Generation vs. Battery State of Charge (SOC): Illustrates how solar generation impacts battery storage.

Battery SOC Over Time: Tracks the battery's charge level throughout the day.

EV Energy Delivered: Displays the total energy delivered to EVs during the charging period.
---
Screen shots
1 <img width="1366" height="768" alt="Screenshot from 2025-09-18 14-23-33" src="https://github.com/user-attachments/assets/a566e513-6f64-47b0-a218-a98ae3e2ddc3" />

2 <img width="1366" height="768" alt="Screenshot from 2025-09-18 14-25-11" src="https://github.com/user-attachments/assets/9cb65e32-5474-47bb-9d16-fe6fddd96f68" />


--
##Observations

Solar Generation: Peaks at 6 kW around midday.

Battery Utilization: Starts at 25 kWh and depletes by the end of the simulation.

Grid Load: Increases during EV charging and evening peak hours.

EV Charging: Delivers a total of 14.8 kWh over the 2-hour charging period.


--
##Future Improvements

Integrate real-time data from actual IoT devices.

Implement machine learning models for predictive energy management.

Develop a user interface for interactive simulation control.

Feel
