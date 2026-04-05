"""
This is the Streamlit app for the Monty Hall problem simulation.
"""

import streamlit as st
from main import simulate_game


st.title(":zap: Monty Hall Problem Simulation")
num_games = st.slider(
    "Select the number of simulations to run:",
    min_value=1,
    max_value=1000,
    value=500,
    step=1,
    key="num_simulations",
)
col1, col2 = st.columns(2)
col1.subheader("Win Rate Without Switching")
col2.subheader("Win Rate With Switching")

chart1 = col1.line_chart(x_label="Number of Simulations", y_label="Win Rate (%)")
chart2 = col2.line_chart(x_label="Number of Simulations", y_label="Win Rate (%)")

if st.button("Run Simulation"):
    win_no_switch = 0
    win_switch = 0

    for i in range(num_games):
        winrate_without_switch, winrate_with_switch = simulate_game(1)

        win_no_switch += winrate_without_switch
        win_switch += winrate_with_switch
        chart1.add_rows([win_no_switch / (i + 1) * 100])
        chart2.add_rows([win_switch / (i + 1) * 100])

    st.success(
        f"""Simulation completed!
        Final win rate:

        without switching: {win_no_switch / num_games * 100:.2f}%,
        with switching: {win_switch / num_games * 100:.2f}%"""
    )
