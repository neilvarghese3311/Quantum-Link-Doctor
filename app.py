
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Quantum Link Doctor",
    page_icon="🛰️",
    layout="wide"
)

st.title("🛰️ Quantum Link Doctor")
st.subheader("Satellite-Based Quantum Communication Diagnostic System")

st.markdown("""
This application simulates a satellite-to-ground Quantum Key Distribution
(QKD) link using the BB84 protocol. It examines photon loss, environmental
interference, detector errors and possible eavesdropping.
""")

# ---------------- SIDEBAR: SIMULATION SETTINGS ----------------

st.sidebar.header("Simulation Controls")

photons = st.sidebar.slider(
    "Number of photons transmitted",
    100, 10000, 2000, 100
)

weather = st.sidebar.selectbox(
    "Atmospheric conditions",
    ["Clear", "Cloudy", "Foggy", "Heavy turbulence"]
)

detector_efficiency = st.sidebar.slider(
    "Detector efficiency (%)",
    10, 100, 85
)

detector_error = st.sidebar.slider(
    "Detector error rate (%)",
    0, 20, 2
)

eavesdropper = st.sidebar.toggle(
    "Enable eavesdropping attack",
    value=False
)

run = st.sidebar.button("Run Simulation", type="primary")

# ---------------- SIMULATION ENGINE ----------------

def simulate_bb84(n, weather, efficiency, detector_error, attack):

    rng = np.random.default_rng()

    # Alice generates random bits and measurement bases
    alice_bits = rng.integers(0, 2, n)
    alice_bases = rng.integers(0, 2, n)

    # Bob randomly selects measurement bases
    bob_bases = rng.integers(0, 2, n)

    # Atmospheric transmission probabilities (simplified model)
    weather_loss = {
        "Clear": 0.05,
        "Cloudy": 0.20,
        "Foggy": 0.40,
        "Heavy turbulence": 0.30
    }

    transmission = 1 - weather_loss[weather]
    transmission *= efficiency / 100

    # Determine which photons reach Bob
    detected = rng.random(n) < transmission

    detected_indices = np.where(detected)[0]

    if len(detected_indices) == 0:
        return None

    # Simulate Bob's measurements
    bob_bits = np.zeros(n, dtype=int)

    if attack:
        # Eve intercepts photons using randomly selected bases
        eve_bases = rng.integers(0, 2, n)
        eve_bits = alice_bits.copy()

        eve_wrong = eve_bases != alice_bases
        eve_bits[eve_wrong] = rng.integers(
            0, 2, np.sum(eve_wrong)
        )

        # Bob receives the state resent by Eve
        bob_wrong = bob_bases != eve_bases
        bob_bits = eve_bits.copy()

        bob_bits[bob_wrong] = rng.integers(
            0, 2, np.sum(bob_wrong)
        )

    else:
        # Without Eve, incompatible bases give random outcomes
        bob_bits = alice_bits.copy()
        incompatible = bob_bases != alice_bases

        bob_bits[incompatible] = rng.integers(
            0, 2, np.sum(incompatible)
        )

    # Apply detector errors
    errors = rng.random(n) < (detector_error / 100)
    bob_bits[errors] = 1 - bob_bits[errors]

    # Keep only photons detected by Bob
    alice_detected = alice_bits[detected_indices]
    bob_detected = bob_bits[detected_indices]

    alice_basis_detected = alice_bases[detected_indices]
    bob_basis_detected = bob_bases[detected_indices]

    # Sift key: retain positions where bases match
    matching = alice_basis_detected == bob_basis_detected

    alice_key = alice_detected[matching]
    bob_key = bob_detected[matching]

    sifted = len(alice_key)

    if sifted > 0:
        qber = np.mean(alice_key != bob_key) * 100
    else:
        qber = 0

    return {
        "sent": n,
        "detected": len(detected_indices),
        "lost": n - len(detected_indices),
        "sifted": sifted,
        "qber": qber,
        "key": bob_key
    }


# ---------------- DIAGNOSTIC ENGINE ----------------

def diagnose(result, weather, efficiency, detector_error, attack):

    if result is None:
        return (
            "CRITICAL: No photons detected.",
            "Possible severe channel loss or detector failure.",
            "Check the receiver, detector and atmospheric channel."
        )

    qber = result["qber"]
    detection_rate = result["detected"] / result["sent"] * 100

    if qber >= 11:
        status = "CRITICAL: Key security compromised"
    elif qber >= 5:
        status = "WARNING: High quantum bit error rate"
    else:
        status = "NORMAL: Communication link operational"

    causes = []
    actions = []

    if attack and qber >= 5:
        causes.append("Possible intercept-resend eavesdropping.")
        actions.append("Investigate the communication channel for interception.")

    if detector_error >= 5:
        causes.append("High detector error rate.")
        actions.append("Calibrate or inspect the receiver detector.")

    if detection_rate < 40:
        causes.append("High photon loss in the communication channel.")
        actions.append("Improve optical alignment and reduce channel attenuation.")

    if weather in ["Cloudy", "Foggy", "Heavy turbulence"]:
        causes.append("Atmospheric conditions may be reducing transmission.")
        actions.append("Consider a clearer transmission window.")

    if not causes:
        causes.append("No major simulated fault detected.")
        actions.append("Continue monitoring link quality.")

    return status, " ".join(causes), " ".join(actions)


# ---------------- MAIN DASHBOARD ----------------

if run:

    result = simulate_bb84(
        photons,
        weather,
        detector_efficiency,
        detector_error,
        eavesdropper
    )

    st.session_state["result"] = result
    st.session_state["settings"] = {
        "weather": weather,
        "efficiency": detector_efficiency,
        "detector_error": detector_error,
        "attack": eavesdropper
    }

if "result" in st.session_state:

    result = st.session_state["result"]
    settings = st.session_state["settings"]

    st.divider()
    st.header("Simulation Results")

    if result is None:
        st.error("No photons reached the receiver. Try changing the conditions.")
    else:
        status, cause, recommendation = diagnose(
            result,
            settings["weather"],
            settings["efficiency"],
            settings["detector_error"],
            settings["attack"]
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Photons Sent", f'{result["sent"]:,}')
        c2.metric("Photons Detected", f'{result["detected"]:,}')
        c3.metric("Sifted Key Bits", f'{result["sifted"]:,}')
        c4.metric("QBER", f'{result["qber"]:.2f}%')

        st.subheader("Communication Status")

        if result["qber"] >= 11:
            st.error(status)
        elif result["qber"] >= 5:
            st.warning(status)
        else:
            st.success(status)

        st.subheader("Fault Diagnosis")
        st.write(cause)

        st.subheader("Recovery Recommendations")
        st.info(recommendation)

        st.subheader("Photon Transmission Analysis")

        chart_data = pd.DataFrame({
            "Category": ["Detected", "Lost", "Sifted"],
            "Photons": [
                result["detected"],
                result["lost"],
                result["sifted"]
            ]
        })

        st.bar_chart(
            chart_data.set_index("Category")
        )

        st.subheader("Quantum Communication Security")

        security_data = pd.DataFrame({
            "Metric": ["QBER", "Security alert threshold"],
            "Percentage": [result["qber"], 11]
        })

        st.bar_chart(
            security_data.set_index("Metric")
        )

        st.subheader("Simulation Configuration")
        st.write({
            "Atmospheric conditions": settings["weather"],
            "Detector efficiency": settings["efficiency"],
            "Detector error": settings["detector_error"],
            "Eavesdropping enabled": settings["attack"]
        })

        st.download_button(
            "Download Simulation Results (CSV)",
            pd.DataFrame([{
                "Photons Sent": result["sent"],
                "Photons Detected": result["detected"],
                "Photons Lost": result["lost"],
                "Sifted Bits": result["sifted"],
                "QBER (%)": result["qber"],
                "Weather": settings["weather"],
                "Eavesdropping": settings["attack"]
            }]).to_csv(index=False),
            file_name="quantum_link_results.csv",
            mime="text/csv"
        )

else:
    st.info("Adjust the simulation settings in the sidebar and click Run Simulation.")

st.divider()
st.caption(
    "Quantum Link Doctor | Educational BB84 Monte Carlo simulation. "
    "Channel and detector parameters are simplified illustrative models."
)
