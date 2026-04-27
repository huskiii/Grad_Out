CREATE SCHEMA IF NOT EXISTS gradout;

CREATE TABLE IF NOT EXISTS gradout.activity (
    id SERIAL PRIMARY KEY,
    title VARCHAR(50) NOT NULL,
    description TEXT NOT NULL
);

-- COPY gradout.activity(id,title,description)
-- FROM '/docker-entrypoint-initdb.d/seeds/activity.csv'
-- DELIMITER ','
-- CSV HEADER;