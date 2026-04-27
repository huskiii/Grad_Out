COPY gradout.skill(id,name,created_at,updated_at)
FROM '/docker-entrypoint-initdb.d/mock_data/skill.csv'
DELIMITER ','
CSV HEADER;