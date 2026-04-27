COPY gradout.course(
  id, code, name, uoc, faculty, level, terms, delivery, prerequisites, overview, created_at, updated_at
)FROM '/docker-entrypoint-initdb.d/mock_data/course.csv'
DELIMITER ','
CSV HEADER;