COPY gradout.skill(id,name)
FROM '/docker-entrypoint-initdb.d/mock_data/skill.csv'
DELIMITER ','
CSV HEADER;

COPY gradout.career_interest(id,name)
FROM '/docker-entrypoint-initdb.d/mock_data/career_interest.csv'
DELIMITER ','
CSV HEADER;

COPY gradout.career_interest_skill(career_interest_id,skill_id)
FROM '/docker-entrypoint-initdb.d/mock_data/career_interest_skill.csv'
DELIMITER ','
CSV HEADER;

COPY gradout.activity(id,title,description,url,type)
FROM '/docker-entrypoint-initdb.d/mock_data/activity.csv'
DELIMITER ','
CSV HEADER;

COPY gradout.alumni(id,name,photo_path,testimonial,degree,career)
FROM '/docker-entrypoint-initdb.d/mock_data/alumni.csv'
DELIMITER ','
CSV HEADER;

COPY gradout.alumni_skill(alumni_id,skill_id)
FROM '/docker-entrypoint-initdb.d/mock_data/alumni_skill.csv'
DELIMITER ','
CSV HEADER;

COPY gradout.course(
  id, code, name, uoc, faculty, level, terms, delivery, prerequisites, overview)
FROM '/docker-entrypoint-initdb.d/mock_data/course.csv'
DELIMITER ','
CSV HEADER;