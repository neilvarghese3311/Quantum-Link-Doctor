# Quantum Link Doctor

**An Intelligent Diagnostic and Threat Detection System for Satellite-Based Quantum Communication**

## Project Overview

Quantum Link Doctor is a Python-based simulation system designed to study satellite-to-ground quantum communication using the BB84 Quantum Key Distribution (QKD) protocol.

It simulates different communication conditions, detects possible security threats and provides rule-based fault diagnosis and recovery recommendations through an interactive dashboard.

## Key Features

- BB84-based quantum key distribution simulation.
- Satellite-to-ground communication scenarios.
- Environmental interference and photon loss simulation.
- Eavesdropping detection using Quantum Bit Error Rate (QBER).
- Rule-based fault diagnosis.
- Recovery recommendations.
- Interactive Streamlit dashboard.
- CSV export and graphical result visualisation.

## Technologies Used

- Python
- Streamlit
- NumPy
- Pandas
- Matplotlib

## Simulation Scenarios

1. Normal communication under clear weather.
2. Weather interference under foggy conditions.
3. Eavesdropping attack under clear weather.
4. Combined weather interference and eavesdropping.

## How to Run

1. Install Python.
2. Clone or download this repository.
3. Open the project folder in a terminal.
4. Install dependencies:

   `python -m pip install -r requirements.txt`

5. Run the application:

   `python -m streamlit run app.py`

6. Open the local URL displayed in the terminal.

## Project Structure

- `app.py` – Main simulation and dashboard.
- `requirements.txt` – Required Python libraries.
- CSV files – Recorded simulation results.
- PNG files – Dashboard screenshots.
- Project report PDF – Detailed project documentation.

## Limitations

This project uses a simplified classical Monte Carlo model to represent BB84 communication behaviour. It does not simulate physical quantum hardware or an actual satellite link. Fault diagnosis is based on predefined rules rather than a trained AI model.

## Author

Neil Varghese

Electronics and Communication Engineering
