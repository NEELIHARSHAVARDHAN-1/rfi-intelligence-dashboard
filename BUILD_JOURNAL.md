\# BUILD JOURNAL



\## Project: Metro Construction Health Monitor



\---



\## Overview



This project was built to transform raw RFI (Request for Inspection) data into actionable insights for metro construction monitoring. The goal was not just visualization, but enabling decision-making through alerts, insights, and predictions.



\---



\## Development Approach



I followed a design-thinking workflow:

1\. Understanding user needs (project managers, engineers)

2\. Identifying pain points (manual tracking, delays, quality issues)

3\. Building a fast prototype

4\. Iterating with improvements and edge-case handling



\---



\## AI Usage Log (Original Prompts Only)



\---



\### Entry 1 — Initial Idea \& Direction



\*\*Tool Used:\*\* ChatGPT  

\*\*Original Prompt:\*\*

> "i will provide the problem statement docs analyze and check feasibility for only 5 hours if you need data set i will provide next now prepare right workflow and road map to complete the work in time"



\*\*Outcome:\*\*

\- Got a structured 5-hour execution plan  

\- Identified core features to prioritize  



\*\*My Contribution:\*\*

\- Decided to use Streamlit for faster development  

\- Focused on high-impact features instead of overbuilding  



\---



\### Entry 2 — Design Thinking \& Feature Planning



\*\*Tool Used:\*\* ChatGPT  

\*\*Original Prompt:\*\*

> "here is the data sets let start work from empathy to prototype faster and efficient"



\*\*Outcome:\*\*

\- Broke problem into empathy → define → ideate → prototype  

\- Identified key features:

&#x20; - Dashboard

&#x20; - Alerts

&#x20; - Insights

&#x20; - Prediction  



\*\*My Contribution:\*\*

\- Chose to prioritize alert system over complex UI  

\- Focused on decision-making instead of just charts  



\---



\### Entry 3 — Building Core Dashboard



\*\*Tool Used:\*\* ChatGPT  

\*\*Original Prompt:\*\*

> "Give me full Streamlit code"



\*\*Outcome:\*\*

\- Received base structure for:

&#x20; - Data loading

&#x20; - Filters

&#x20; - Metrics  



\*\*My Contribution:\*\*

\- Implemented filters properly  

\- Verified logic using dataset in Colab  

\- Adjusted layout for clarity  



\---



\### Entry 4 — Adding Charts



\*\*Tool Used:\*\* ChatGPT  

\*\*Original Prompt:\*\*

> "Next step"



\*\*Outcome:\*\*

\- Added required charts:

&#x20; - Closure rate

&#x20; - SLA breaches

&#x20; - Monthly trends

&#x20; - Contractor performance  



\*\*My Contribution:\*\*

\- Tested charts with filters  

\- Ensured correct aggregation logic  



\---



\### Entry 5 — Debugging Environment Issue



\*\*Tool Used:\*\* ChatGPT  

\*\*Original Prompt:\*\*

> "ModuleNotFoundError: No module named plotly"



\*\*Outcome:\*\*

\- Identified Python environment mismatch  

\- Fixed installation for correct Python version  



\*\*My Contribution:\*\*

\- Executed fix manually  

\- Verified working environment  



\---



\### Entry 6 — Improving UX (Empty Graph Issue)



\*\*Tool Used:\*\* ChatGPT  

\*\*Original Prompt:\*\*

> "when i apply filter some chart are not showing analytics if it was caused due to no data for that then remove that chart by using if else logic to avoid empty charts"



\*\*Outcome:\*\*

\- Learned to handle empty datasets  

\- Added conditional rendering  



\*\*My Contribution:\*\*

\- Extended logic further:

&#x20; - Handled single data point issue  

&#x20; - Avoided misleading graphs  



\---



\### Entry 7 — Full Code Optimization



\*\*Tool Used:\*\* ChatGPT  

\*\*Original Prompt:\*\*

> "add comments and update the code correctly"



\*\*Outcome:\*\*

\- Cleaned and structured code  

\- Improved readability  



\*\*My Contribution:\*\*

\- Verified all features work with filters  

\- Removed duplicate logic  



\---



\### Entry 8 — Final Robust Version



\*\*Tool Used:\*\* ChatGPT  

\*\*Original Prompt:\*\*

> "ensure it for all graph and all possible filters now give full code"



\*\*Outcome:\*\*

\- Fully robust app:

&#x20; - No empty charts

&#x20; - Works for all filters  



\*\*My Contribution:\*\*

\- Tested multiple filter combinations  

\- Ensured consistent behavior  



\---



\### Entry 9 — Export Feature



\*\*Tool Used:\*\* ChatGPT  

\*\*Original Prompt:\*\*

> "add export report button"



\*\*Outcome:\*\*

\- Added CSV download functionality  

\- Included summary export  



\*\*My Contribution:\*\*

\- Integrated with filtered data  

\- Added timestamp for usability  



\---



\### Entry 10 — Final Code



\*\*Tool Used:\*\* ChatGPT  

\*\*Original Prompt:\*\*

> "give me app.py code"



\*\*Outcome:\*\*

\- Complete final version of application  



\*\*My Contribution:\*\*

\- Verified full app end-to-end  

\- Ensured no errors during execution  



\---



\## Challenges Faced



\- Python environment mismatch (plotly issue)  

\- Handling edge cases (empty filters, single data point)  

\- Avoiding misleading insights  

\- Managing time efficiently within 5 hours  



\---



\## Key Learnings



\- Building useful systems > building complex UI  

\- Alerts and insights are more valuable than charts  

\- Edge-case handling is critical for real-world apps  

\- AI is helpful, but validation and thinking are essential  



\---



\## Final Outcome



Built a complete system with:

\- Interactive dashboard  

\- Alert engine  

\- Insight generation  

\- Prediction logic  

\- Export functionality  



\---



\## Conclusion



This project demonstrates how AI-assisted development combined with human decision-making can rapidly build a functional, real-world solution.



The focus was on \*\*problem-solving and usability\*\*, not just implementation.



\---

