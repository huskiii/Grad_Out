CREATE SCHEMA IF NOT EXISTS gradout;

CREATE TABLE IF NOT EXISTS gradout.alumni (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    photo_path VARCHAR(50) NOT NULL,
    testimonial TEXT NOT NULL,
    degree VARCHAR(50) NOT NULL,
    career VARCHAR(50) NOT NULL
);

-- COPY gradout.alumni(id,name,photo_path,testimonial,degree,career)
-- FROM '/docker-entrypoint-initdb.d/seeds/testimonial.csv'
-- DELIMITER ','
-- CSV HEADER;