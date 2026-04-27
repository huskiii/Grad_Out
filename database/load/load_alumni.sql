COPY gradout.alumni(id,name,photo_path,testimonial,degree,career,created_at,updated_at)
FROM '/docker-entrypoint-initdb.d/mock_data/alumni.csv'
DELIMITER ','
CSV HEADER;

COPY gradout.alumni_skill(alumni_id,skill_id,created_at,updated_at)
FROM '/docker-entrypoint-initdb.d/mock_data/alumni_skill.csv'
DELIMITER ','
CSV HEADER;