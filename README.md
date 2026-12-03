# Melbourne Train Reliability Intelligence

🚧 **In progress** (started Dec 2026)

An end-to-end data project analysing how reliable Melbourne's metro trains really are, using live data from Transport Victoria's GTFS-Realtime feed.

## Goals
- **Data pipeline:** collect live train delays every 10–15 minutes into a SQL database
- **Analysis:** which lines and stations are most delayed, at what times, and how weather affects them
- **Machine learning:** predict delay risk for a given line and time
- **AI assistant:** ask questions in plain English ("How reliable is the Frankston line on Monday mornings?")
- **Dashboard:** a public, interactive dashboard of the findings

## Progress
- [x] Live GTFS-Realtime feed connected (1,905 stop updates in the first pull)
- [ ] Automated data collector
- [ ] SQL data model + weather data
- [ ] Exploratory analysis
- [ ] Delay prediction model
- [ ] Dashboard + AI chat
- [ ] Deployment

## Tech stack
Python · pandas · SQL (PostgreSQL) · GTFS-Realtime · LightGBM · Streamlit · LLM API

## Data
Public transport data from the [Transport Victoria Open Data Portal](https://opendata.transport.vic.gov.au/), licensed under CC BY 4.0.
