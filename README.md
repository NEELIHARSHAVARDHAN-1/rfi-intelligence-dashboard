\# Metro Construction Health Monitor (AI-PMS RFI Dashboard)



\## Overview

This project is developed for the AI-PMS Selection Hackathon. It is a web-based dashboard that analyzes and visualizes a construction RFI (Request for Information) dataset.



The application processes the dataset, generates insights, and provides an interactive interface for exploring patterns and trends.



\---
\## Core Value

This system goes beyond visualization by:
- Detecting critical project risks automatically
- Highlighting SLA breaches and quality issues
- Providing actionable insights for decision-making


\## Features

\### Alert Engine

- Detects SLA breaches automatically
- Identifies high rejection stations
- Flags repeated failures

\### Prediction

- Identifies high-risk RFIs likely to breach SLA

\### Data Processing

\- Loads and processes the RFI dataset

\- Cleans and structures data for analysis



\### Dashboard

\- Interactive web interface built using Streamlit

\- Dynamic filtering options

\- Multiple charts and visualizations

\- Conditional rendering to avoid empty charts



\### Insights

\- Time-based trend analysis

\- Category-wise breakdown

\- Pattern identification from dataset



\### Export Functionality

\- Export filtered data for reporting and analysis



\---



\## Tech Stack



\- Python

\- Streamlit

\- Pandas

\- Plotly (for interactive charts)



\---



\## Project Structure





project/

│── app.py

│── hackathon\_rfi\_dataset.csv

│── README.md

│── BUILD\_JOURNAL.md

│── demo.mp4





\---



\## Installation



Clone the repository:



https://github.com/NEELIHARSHAVARDHAN-1/rfi-intelligence-dashboard.git



cd ai-pms-rfi-dashboard

\## How to Run

1. Install dependencies:
   pip install streamlit pandas plotly

2. Run the app:
   streamlit run app.py

\---



\## Dataset



\- File: hackathon\_rfi\_dataset.csv

\- Contains 500 RFIs

\- Used for all analysis and visualization



\---



\## Usage



1\. Run the application

2\. Apply filters such as date, category, or status

3\. Explore charts and insights

4\. Export filtered data if required



\---



\## Build Journal



The project includes a BUILD\_JOURNAL.md file documenting:

\- AI tools used

\- Development steps

\- Prompt iterations and approach



\---



\## Demo Video



\- File: demo.mp4

\- Duration: approximately 3 minutes

\- Demonstrates application workflow and features



\---



\## Submission Contents



This repository includes:

\- Source code (fully runnable)

\- README.md

\- BUILD\_JOURNAL.md

\- Demo video



\---



\## Key Implementation Details



\- Charts are displayed only when data is available

\- Filters dynamically update all visualizations

\- Clean and modular code structure



\---



\## Assumptions



\- Dataset is clean and consistent

\- Analysis is based only on provided data

\- No domain-specific knowledge required



\---



\## Limitations



\- No real-time data integration

\- Limited to provided dataset scope



\---



\## Future Improvements



\- Machine learning-based predictions

\- Real-time data integration

\- Cloud deployment



\---



\## Author



Name: Neeli Harsha Vardhan  

Submission for AI-PMS Hackathon

\## Summary

This project demonstrates how raw construction data can be transformed into actionable intelligence, enabling faster and more effective project management decisions.
\## Key Highlight

The system intelligently avoids displaying empty or misleading charts, ensuring a clean and meaningful user experience under all filter conditions.