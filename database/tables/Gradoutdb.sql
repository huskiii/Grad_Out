CREATE SCHEMA IF NOT EXISTS gradout;
SET search_path TO gradout;

CREATE TABLE "user" (
  "id" SERIAL PRIMARY KEY,
  "email" VARCHAR(255) UNIQUE NOT NULL,
  "password" TEXT NOT NULL,
  "created_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP),
  "updated_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP)
);

CREATE TABLE "profile" (
  "id" SERIAL PRIMARY KEY,
  "program_of_study" VARCHAR(255) NOT NULL,
  "work_experiences" TEXT,
  "certification" VARCHAR(100),
  "soft_skills" TEXT NOT NULL,
  "avatar_path" TEXT,
  "created_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP),
  "updated_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP),
  "user_id" int UNIQUE NOT NULL,
  "career_interest_id" int NOT NULL
);

CREATE TABLE "career_interest" (
  "id" SERIAL PRIMARY KEY,
  "name" VARCHAR(150) NOT NULL UNIQUE,
  "created_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP),
  "updated_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP)
);

CREATE TABLE "alumni" (
  "id" SERIAL PRIMARY KEY,
  "name" VARCHAR(255) NOT NULL,
  "photo_path" VARCHAR(255) NOT NULL,
  "testimonial" TEXT NOT NULL,
  "degree" VARCHAR(255) NOT NULL,
  "career" VARCHAR(255) NOT NULL,
  "created_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP),
  "updated_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP)
);

CREATE TABLE "activity" (
  "id" SERIAL PRIMARY KEY,
  "title" VARCHAR(255) NOT NULL,
  "description" TEXT NOT NULL,
  "url" TEXT NOT NULL,
  "type" TEXT NOT NULL,
  "created_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP),
  "updated_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP)
);

CREATE TABLE "course" (
  "id" SERIAL PRIMARY KEY,
  "code" VARCHAR(50) NOT NULL,
  "name" VARCHAR(200) NOT NULL,
  "uoc" int NOT NULL,
  "faculty" VARCHAR(100) NOT NULL,
  "level" VARCHAR(50) NOT NULL,
  "terms" VARCHAR(50),
  "delivery" VARCHAR(50) NOT NULL,
  "prerequisites" TEXT,
  "overview" TEXT,
  "created_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP),
  "updated_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP)
);

CREATE TABLE "skill" (
  "id" SERIAL PRIMARY KEY,
  "name" VARCHAR(50) NOT NULL,
  "created_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP),
  "updated_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP)
);

CREATE TABLE "profile_skill" (
  "profile_id" int,
  "skill_id" int,
  PRIMARY KEY (profile_id, skill_id),
  "created_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP),
  "updated_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP)
);

CREATE TABLE "profile_activity" (
  "profile_id" int,
  "activity_id" int,
  PRIMARY KEY (profile_id, activity_id),
  "created_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP),
  "updated_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP)
);

CREATE TABLE "alumni_skill" (
  "alumni_id" int,
  "skill_id" int,
  PRIMARY KEY (alumni_id,skill_id),
  "created_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP),
  "updated_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP)
);

CREATE TABLE "career_interest_skill" (
  "career_interest_id" int,
  "skill_id" int,
  PRIMARY KEY (career_interest_id, skill_id),
  "created_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP),
  "updated_at" TIMESTAMP DEFAULT (CURRENT_TIMESTAMP)
);

ALTER TABLE "profile" ADD FOREIGN KEY ("user_id") REFERENCES "user" ("id");

ALTER TABLE "profile" ADD FOREIGN KEY ("career_interest_id") REFERENCES "career_interest" ("id");

ALTER TABLE "profile_skill" ADD FOREIGN KEY ("profile_id") REFERENCES "profile" ("id");

ALTER TABLE "profile_skill" ADD FOREIGN KEY ("skill_id") REFERENCES "skill" ("id");

ALTER TABLE "alumni_skill" ADD FOREIGN KEY ("alumni_id") REFERENCES "alumni" ("id");

ALTER TABLE "alumni_skill" ADD FOREIGN KEY ("skill_id") REFERENCES "skill" ("id");

ALTER TABLE "career_interest_skill" ADD FOREIGN KEY ("career_interest_id") REFERENCES "career_interest" ("id");

ALTER TABLE "career_interest_skill" ADD FOREIGN KEY ("skill_id") REFERENCES "skill" ("id");

ALTER TABLE "profile_activity" ADD FOREIGN KEY ("profile_id") REFERENCES "profile" ("id");

ALTER TABLE "profile_activity" ADD FOREIGN KEY ("activity_id") REFERENCES "activity" ("id");