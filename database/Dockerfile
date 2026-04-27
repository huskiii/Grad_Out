FROM postgres:15

# Copy the schema
COPY tables/Gradoutdb.sql /docker-entrypoint-initdb.d/Gradoutdb.sql

# Copy the data loader
COPY load/load.sql /docker-entrypoint-initdb.d/load.sql

# COPY load/load_alumni.sql /docker-entrypoint-initdb.d/load_alumni.sql
# COPY load/load_activity.sql /docker-entrypoint-initdb.d/load_activity.sql
# COPY load/load_01_skill.sql /docker-entrypoint-initdb.d/load_01_skill.sql
# COPY load/load_02_career_interest.sql /docker-entrypoint-initdb.d/load_02_career_interest.sql
# COPY load/load_course.sql /docker-entrypoint-initdb.d/load_course.sql

# Copy the CSV seed
COPY mock_data/skill.csv /docker-entrypoint-initdb.d/mock_data/skill.csv
COPY mock_data/alumni.csv /docker-entrypoint-initdb.d/mock_data/alumni.csv
COPY mock_data/activity.csv /docker-entrypoint-initdb.d/mock_data/activity.csv
COPY mock_data/course.csv /docker-entrypoint-initdb.d/mock_data/course.csv
COPY mock_data/career_interest.csv /docker-entrypoint-initdb.d/mock_data/career_interest.csv
COPY mock_data/career_interest_skill.csv /docker-entrypoint-initdb.d/mock_data/career_interest_skill.csv
COPY mock_data/alumni_skill.csv /docker-entrypoint-initdb.d/mock_data/alumni_skill.csv


# docker run -d \
#   --name gradout-database \
#   -e POSTGRES_USER=admin \
#   -e POSTGRES_PASSWORD=admin \
#   -e POSTGRES_DB=gradout \
#   -p 5433:5432 \
#   database