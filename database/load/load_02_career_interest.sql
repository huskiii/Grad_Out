COPY gradout.career_interest(id,name,created_at,updated_at)
FROM '/docker-entrypoint-initdb.d/mock_data/career_interest.csv'
DELIMITER ','
CSV HEADER;

COPY gradout.career_interest_skill(career_interest_id,skill_id,created_at,updated_at)
FROM '/docker-entrypoint-initdb.d/mock_data/career_interest_skill.csv'
DELIMITER ','
CSV HEADER;