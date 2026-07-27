-- Drop the database if it already exists
DROP DATABASE IF EXISTS cities_info ;

-- Create the database
CREATE DATABASE cities_info;

-- Use the database
USE cities_info;

-- Create the 'countries' table
CREATE TABLE countries (
    country_id INT AUTO_INCREMENT, -- Automatically generated ID for each country
    country_name VARCHAR(255) NOT NULL UNIQUE, -- Name of the country
    PRIMARY KEY (country_id) -- Primary key to uniquely identify each country
);

-- Create the 'cities' table
CREATE TABLE cities (
    city_id INT AUTO_INCREMENT, -- Automatically generated ID for each city
    city_name VARCHAR(255) NOT NULL, -- Name of the city
    population INT NOT NULL, -- population of the city
    lat VARCHAR(255) NOT NULL, -- latitude of the city
    lon VARCHAR(255) NOT NULL, -- longitude of the city
    country_id INT, -- ID of the country the city is in
    PRIMARY KEY (city_id), -- Primary key to uniquely identify each city
    FOREIGN KEY (country_id) REFERENCES countries(country_id) -- Foreign key to connect each city to its country
);

CREATE TABLE weather (
    weather_id INT AUTO_INCREMENT,
    city_id INT,
    datetime DATETIME,
    temperature FLOAT,
    humidity INT,
    description VARCHAR(255),
    PRIMARY KEY (weather_id),
    FOREIGN KEY (city_id) REFERENCES cities(city_id)
);



SELECT * FROM weather;

