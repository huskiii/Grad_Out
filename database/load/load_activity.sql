COPY gradout.activity(id,title,description,url,type,created_at,updated_at)
FROM '/docker-entrypoint-initdb.d/mock_data/activity.csv'
DELIMITER ','
CSV HEADER;