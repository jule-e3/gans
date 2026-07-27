# Gans E-Scooter Data Pipeline 🚲

## Project Overview

This project was developed as part of my Data Analytics training and focuses on building an end-to-end **ETL (Extract, Transform, Load) pipeline** for Gans, a fictional e-scooter sharing company.

Gans aims to expand its e-scooter services to major cities worldwide. To support operational decisions, the company needs structured data about potential markets, including city characteristics, weather conditions, airport connectivity, and flight arrivals.

The goal of this project was to collect data from multiple sources, transform and clean the information using Python and pandas, and store the final datasets in a relational SQL database.

---

# Project Goals

The pipeline was designed to collect and organize information that could help Gans understand factors influencing e-scooter demand, such as:

- City population and size
- Weather conditions affecting scooter usage
- Airport accessibility and tourism potential
- Flight arrivals bringing potential users into cities

The final result is a structured database that can be used for further analysis.

---

# ETL Pipeline

## 1. Extract

Data was collected from three different sources:

### Web Scraping
City information was extracted from publicly available web sources, including:

- City names
- Countries
- Population data
- Geographic information

### APIs

Two APIs were integrated into the pipeline:

**OpenWeather API**
- Current and forecast weather information
- Temperature
- Humidity
- Weather conditions

**AeroDataBox API**
- Airport information
- ICAO airport codes
- Flight arrival data
- Airline information
- Scheduled arrival times

---

# 2. Transform

The extracted data was cleaned and transformed using Python and pandas.

Main transformation steps included:

- Selecting relevant columns
- Cleaning and restructuring nested API responses
- Creating relationships between datasets
- Adding timestamps for collected data
- Removing duplicate entries
- Preparing datasets for relational database storage

---

# 3. Load

The transformed datasets were loaded into a MySQL database.

The database was structured using relational tables:

### Database tables:

**cities**
- city_id
- city_name
- country_name

**populations**
- city_id
- population
- timestamp_population

**weathers**
- weather_id
- city_id
- datetime
- temperature
- humidity
- description

**airports**
- icao
- airport_name

**cities_airports**
- city_id
- icao

**flights**
- flight_id
- flight_number
- departure_airport_icao
- arrival_airport_icao
- scheduled_arrival_time

---

# Technologies Used

### Programming & Data Processing
- Python
- pandas
- requests
- BeautifulSoup

### Database
- MySQL
- SQLAlchemy

### APIs
- OpenWeather API
- AeroDataBox API

### Development Environment
- Jupyter Notebook
- GitHub

---

# Challenges & Solutions

## Handling API limitations

Some APIs had request limits and restrictions on query time ranges.  
To overcome this, API calls were optimized by splitting requests into smaller time intervals and adding delays between requests.

## Working with nested API responses

Flight data was returned as deeply nested JSON objects.  
The data was parsed and transformed into structured tables suitable for SQL storage.

## Designing a relational database

The original datasets contained overlapping information. A relational database structure was created to avoid unnecessary duplication and establish clear relationships between entities.

---

# Key Learnings

Through this project, I gained practical experience with:

- Designing and implementing an ETL pipeline
- Extracting data from APIs and websites
- Transforming unstructured data into analysis-ready formats
- Working with relational database design
- Connecting Python workflows with SQL databases
- Handling real-world data quality issues

---

# Future Improvements

Possible extensions of this project include:

- Adding more cities and historical weather data
- Integrating scooter demand data
- Building dashboards for operational decision-making
- Adding automated pipeline scheduling
- Performing demand prediction models

---

