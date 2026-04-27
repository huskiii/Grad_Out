# GradOut

This repo is the project repo for GradOut.

## Installation steps
1. Clone the repo
2. Navigate to the root folder
3. Run 

   ```bash
   docker compose up -d
   ```

4. To access the frontend
Open a local browser and go to `http://localhost:5173`
5. To access the backend
Open a local browser and go to `http://localhost:8000`
## Architecture

The backend is implemented in Python using FastAPI for REST API routing, Uvicorn for the web server, Pydantic for data validation, and SQLAlchemy for database interactions.

### Backend
Backend is separated into four layers:
- Presentation layer: Handles API endpoints and request/response processing.
- Application layer: Contains business logic.
- Persistence layer: Abstracts database operations, providing interfaces for data access.
- Database layer: Direct interaction with the database, implementing CRUD operations using SQLAlchemy ORM.

### Frontend
Frontend is composed of 4 main pages:
  - `Dashboard` – Entry page with language switch, and navigate to key features
  - `Profile` – Create/Edit user profile: program of study, career interests, soft skills, technical skills, work experiences, certifications, campus activities; displays existing skills and skill gaps; shows recommendation of Alumni Testimonials and courses/activities
  - `Alumni` – Alumni testimonials list with search, filter, pagination, and recommendation mode
  - `Activities/Courses` – Recommended courses and campus activities


## Infrastructure
- Frontend runs on localhost port 5173 (mapped from container port 3000)
- Backend runs on localhost port 8000 (mapped from container port 8000)

## Core Features
### Backend
- User authentication and authorization  
- User management: registration and login.
- Course management: retrieving, recommending, and optionally filtering/searching courses.  
- Alumni management: retrieving and optionally filtering/searching alumni data.
- Recommendation system: matches users with relevant courses, alumni testimonials, and career opportunities based on their profiles and preferences.

### Frontend
- Users can log in or register an account.

- Users can create and edit their personal profile, including program of study, career interests, soft skills, technical skills, work experiences, certifications, and campus activities.

- Users can view personalised recommendations of alumni testimonials, UNSW courses, and campus activities based on their profile.

- Users can search, filter, and paginate alumni testimonials, and toggle between full list and recommendation mode.

- Users can search and filter recommended courses and campus activities to discover relevant opportunities.



## Tests
### Backend
**Test method:**  
We use pytest as the backend testing framework.

**Testing strategy:**
1. Unit Tests:
   - Cover individual modules in the application, database and presentation layers.
   - Verify core business logic, database queries, and utility functions independently.
   - Mock external dependencies to ensure isolated testing.
2. Integration Tests:
   - Test interactions between different components, such as API routes, database operations, and external services.
   - Verify that the system works as expected when components are integrated.
#### Prerequisites
* **Python >= 3.10**
* **Virtual Python environment**
  1. Navigate to the backend folder
  
      ```bash
      cd backend
      ```

  2. Create virtual python environment:
  
      ```bash
      python -m venv venv
      ```

  3. Activate venv:
  - Windows:
  
      ```bash
      .\venv\Scriots\Activate
      ```

  - Linux(MacOS):
  
      ```bash
      source venv/bin/activate
      ```

**How to run tests:**
1. Navigate to the backend folder
2. Install dependencies: 

   ```bash
   pip install -r requirements.txt
   ```

3. Run 

   ```bash
   pytest
   ```

**View the test coverage(also under backend folder):**
1. Install coverage: 

   ```bash
   pip install coverage
   ```

2. Run 

   ```bash
   coverage run -m pytest
   ```

3. Generate the HTML coverage report(filter test files):

   ```bash
   coverage html --omit="tests/*" 
   ```

4. Open the index.html report in the browser:
   - Windows:
   
   ```bash 
   start htmlcov\index.html 
   ``` 

   - Linux(MacOS):
   
   ```bash 
   open htmlcov/index.html
   ```

**Overall coverage is 89% (Application layer is 95%)**
![application_layer_coverage.png](application_layer_coverage.png)


### Frontend
> File: `cypress/e2e/full_user_flow.cy.js`
> Purpose: End-to-end test that exercises a real student journey across **Login → Profile → Alumni → Dashboard → Activities**.

#### Coverage
* **Landing & Auth** 

  * Visit `/` and navigate to `/login`
  * **Register** a new user (unique email via `Date.now()`), then **Log in**
  * Assert redirect to Dashboard and `localStorage` has `token` / `userId`

* **Profile**

  * Open **Profile** page
  * Click **Create**, fill in:

    * Program of Study
    * Career Interest (e.g., *Civil Engineer*)
    * Soft Skill (e.g., *Communication*)
    * Technical Skill (e.g., *Civil 3D*)
  * Save and verify success UI

* **Alumni**

  * From **Dashboard → Alumni Testimonials** (More) go to `/alumni`
  * Verify cards render; paginate (Next/Prev)
  * **Recommendation toggle** on/off (or `.recommend-button`)
  * **Search** (e.g., “Engineer”)
  * **Filter** by Skill and Degree

* **Dashboard & Activities**

  * Click app logo to return to `/`
  * Go to **Activities** (`/activities`) and click the **Recommendation** button


#### Prerequisites
* **Node >= 20**

* **Cypress** installed locally (`devDependencies`)

  ```bash
  npm i -D cypress@^14
  ```

#### How to run

1. Navigate to the root folder
2. Run the project：

    ```bash
    docker compose up -d
    ```

3. Navigate to the frontend folder

    ```bash
    cd frontend
    ```
  
4. Open Cypress app

    ```bash
    npx cypress open
    ```

    Then run **full\_user\_flow\.cy.js**.

5. Headless (CI)

    ```bash
    npx cypress run --spec cypress/e2e/full_user_flow.cy.js
    ```

6. View the test results:
    - View the test results in the terminal where you ran the test.

## Maintainers

**Frontend：**
- Hilda Liu - xiaotong.liu3@student.unsw.edu.au
- Cynthia Chen - yunru.chen1@student.unsw.edu.au
- Yichen Wang - yichen.wang10@student.unsw.edu.au
------
**Backend：**
- Yingying Xue - yingying.xue@student.unsw.edu.au
- Alan Tam - a.k.tam@student.unsw.edu.au
- Yiru Liu - yiru.liu@student.unsw.edu.au