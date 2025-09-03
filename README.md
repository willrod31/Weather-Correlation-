Hanover Baseball Weather Analysis

This project explores the relationship between weather conditions and the Hanover College baseball team’s 2025 season performance. It was completed during my May Term Data Wrangling & Management course as a way to practice real-world data workflows: scraping, cleaning, storing, and analyzing data.

🚀 Project Overview

Data Collection: Scraped Hanover’s 2025 baseball schedule.

Database Management: Stored game and weather data in an SQLite database (hanover.db).

Data Wrangling: Cleaned and transformed the data using Pandas.

Analysis: Measured win/loss records by temperature range and weather condition.

Visualization: Generated bar charts with Matplotlib to highlight performance trends.

📊 Key Insights

The team’s performance varied across temperature ranges (30–40°F up to 70°F+).

Win percentage showed clear differences depending on conditions (sunny, cloudy, rainy).

Building a reusable data pipeline made the process scalable and adaptable for future seasons.

🛠️ Tech Stack

Python (data wrangling & analysis)

Pandas (data manipulation)

SQLite (database storage & queries)

Matplotlib (data visualization)

📂 Files

scrapeAndIntoJSON.py – Scrapes Hanover’s schedule and outputs JSON.

fromJSONToCouchDb.py – Imports JSON data into CouchDB (experimental).

fromCouchDbIntoNeo4j.py – Transfers data into Neo4j for relationship analysis.

reports.py – Runs queries, analyzes results, and creates charts (.png).

📸 Example Output

temp_range_win_loss.png → Win/loss record by temperature range

condition_win_pct.png → Win percentage by weather condition

🔮 Future Improvements

Expand dataset with more seasons or other teams for comparison.

Automate scraping & updates via scheduled jobs.

Explore advanced visualizations or dashboards (Plotly, Tableau).

Integrate APIs for real-time weather or sports data.

💡 This project helped me improve my skills in data wrangling, database design, and visualization. If you’d like to dive into the code or collaborate on extending the analysis, feel free to reach out!

Do you want me to also add setup instructions (like how to run reports.py and see the charts), or keep it more as a portfolio-style README?
