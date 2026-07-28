-- Drop the database if it already exists
DROP DATABASE IF EXISTS cities_info ;

-- Create the database
CREATE DATABASE cities_info;

-- Use the database
USE cities_info;

CREATE TABLE cities (
    city_id INT AUTO_INCREMENT, -- Automatically generated ID for each city
    city_name VARCHAR(255) NOT NULL, -- Name of the city
    country_name VARCHAR(255) NOT NULL, -- Name of the country
    PRIMARY KEY (city_id) -- Primary key to uniquely identify each city
);

CREATE TABLE populations (
    city_id INT,
    population INT NOT NULL,
    timestamp_population DATETIME,
    FOREIGN KEY (city_id) REFERENCES cities(city_id)
);

CREATE TABLE weather (
    weather_id INT AUTO_INCREMENT,
    city_id INT NOT NULL,
    datetime DATETIME,
    temperature FLOAT,
    humidity INT,
    description VARCHAR(255),
    PRIMARY KEY (weather_id),
    FOREIGN KEY (city_id) REFERENCES cities(city_id)
);

CREATE TABLE airports (
    icao VARCHAR(10) NOT NULL,
    airport_name VARCHAR(255) NOT NULL,
    PRIMARY KEY (icao)
);

CREATE TABLE cities_airports (
    city_id INT NOT NULL,
    icao VARCHAR(10) NOT NULL,
    FOREIGN KEY (city_id) REFERENCES cities(city_id),
    FOREIGN KEY (icao) REFERENCES airports(icao)
    
);

CREATE TABLE flights (
    flight_id INT AUTO_INCREMENT,
    flight_number VARCHAR(20),
    departure_airport_icao VARCHAR(10) NOT NULL,
    arrival_airport_icao VARCHAR(10) NOT NULL,
    scheduled_arrival_time DATETIME,
    PRIMARY KEY (flight_id),
    FOREIGN KEY (arrival_airport_icao) REFERENCES airports(icao)
    
);

-- TEST: Which cities have the most arriving flights?
SELECT 
    arrival_airport_icao, 
    COUNT(*) AS number_of_flights
FROM flights
GROUP BY arrival_airport_icao;

-- TEST: join
SELECT 
    c.city_name,
    a.airport_name
FROM cities c
JOIN cities_airports ca
    ON c.city_id = ca.city_id
JOIN airports a
    ON ca.icao = a.icao;
