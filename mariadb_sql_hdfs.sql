create database project; 
use project; 
 
create table air_pollution (
    id int auto_increment primary key, 
    country varchar(100), 
    city varchar (100), 
    aqi_value int, 
    aqi_category enum('Good', 'Moderate', 'Unhealthy for Sensitive Groups', 'Unhealthy', 'Very Unhealthy', 'Hazardous'), 
    co_aqi_value int, 
    co_aqi_category enum('Good', 'Moderate', 'Unhealthy for Sensitive Groups', 'Unhealthy', 'Very Unhealthy', 'Hazardous'), 
    ozone_aqi_value int, 
    ozone_aqi_category enum('Good', 'Moderate', 'Unhealthy for Sensitive Groups', 'Unhealthy', 'Very Unhealthy', 'Hazardous'), 
    no2_aqi_value int, 
    no2_aqi_category enum('Good', 'Moderate', 'Unhealthy for Sensitive Groups', 'Unhealthy', 'Very Unhealthy', 'Hazardous'), 
    pm2_5_aqi_value int, 
    pm2_5_aqi_category enum('Good', 'Moderate', 'Unhealthy for Sensitive Groups', 'Unhealthy', 'Very Unhealthy', 'Hazardous') 
); 
 
load data infile './data.csv' 
into table air_pollution 
fields terminated by ',' 
lines terminated by '\r' 
ignore 1 lines 
(country, city, aqi_value, aqi_category, co_aqi_value, co_aqi_category, ozone_aqi_value, ozone_aqi_category, no2_aqi_value, no2_aqi_category, pm2_5_aqi_value, pm2_5_aqi_category); 

select * from air_pollution limit 5\G; 

exit;