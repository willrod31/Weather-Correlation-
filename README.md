Hanover Baseball Weather Analysis

This project looks at how weather conditions affected the Hanover College baseball team's performance during the 2025 season. I built it during my May Term Data Wrangling and Management course to get hands on practice with a full data workflow: scraping, cleaning, storing, and analyzing data.

Project Overview

I scraped Hanover's 2025 baseball schedule and stored the game and weather data in an SQLite database (hanover.db). From there I cleaned and transformed everything with Pandas, then measured win/loss records against temperature range and weather condition. I used Matplotlib to build bar charts showing the performance trends.

Key Insights

The team's performance varied noticeably across temperature ranges, from the 30 to 40 degree range up through 70 plus. Win percentage also showed clear differences depending on conditions like sunny, cloudy, or rainy days. Building this as a reusable pipeline means it's easy to rerun for future seasons instead of starting from scratch each time.

Tech Stack

Python for the wrangling and analysis, Pandas for data manipulation, SQLite for storage and queries, and Matplotlib for visualization.

Files

scrapeAndIntoJSON.py scrapes Hanover's schedule and outputs JSON.
fromJSONToCouchDb.py imports the JSON data into CouchDB (experimental).
fromCouchDbIntoNeo4j.py transfers data into Neo4j for relationship analysis.
reports.py runs the queries, does the analysis, and generates the charts as PNGs.

Example Output

temp_range_win_loss.png shows the win/loss record by temperature range.
condition_win_pct.png shows win percentage by weather condition.

Future Improvements

I'd like to expand the dataset with more seasons or other teams for comparison, automate the scraping and updates with scheduled jobs, and try building out a dashboard with Plotly or Tableau instead of static charts. Integrating a live weather or sports API instead of static data would also be a good next step.

This project helped me get a lot more comfortable with data wrangling, database design, and visualization end to end.
Do you want me to also add setup instructions (like how to run reports.py and see the charts), or keep it more as a portfolio-style README?
