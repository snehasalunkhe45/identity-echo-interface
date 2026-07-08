# The Identity Echo Interface (Echo Chamber 9000)

A Streamlit-based interactive web interface built for the **MirAI School of Technology - Virtual Summer Internship 2026 (The "AI Builder" Track)**.

## Overview
This application collects multiple data inputs from a user (Name and Message), waits for an execution command via a transmission button, and conditionally processes that data. It demonstrates how Streamlit abstracts away HTML and JavaScript, enabling rapid frontend web development purely in Python.

## Features
- **The UI Shell:** A formal and clean user interface utilizing Streamlit's `st.title` and `st.write` components.
- **Multi-Data Collection:** Collects user names and messages seamlessly.
- **Conditional Routing:** Gracefully handles empty data submissions and edge cases with distinct error and warning messages.
- **Formatted Outputs:** Successfully transmitted messages are rendered back to the user via a dynamically formatted success banner.
- **[Advanced Challenge] Token Cost Estimator:** Integrates AI infrastructure knowledge by calculating and displaying the estimated token consumption of a message based on a standard heuristic (1 token ≈ 4 characters).

## Requirements
- Python 3.7+
- Streamlit

## Setup and Execution
1. Install Streamlit (if not already installed):
   ```bash
   pip install streamlit
   ```

2. Navigate to the project directory and run the application:
   ```bash
   streamlit run app.py
   ```

3. Open your browser to the local URL provided in the terminal (typically `http://localhost:8501`).

## Author
MirAI School of Technology Intern
