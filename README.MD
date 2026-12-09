# OrgVehro
[![python](https://img.shields.io/badge/Python-3.15.2-3776AB.svg?style=flat&logo=python&logoColor=white)](https://www.python.org)

## Requirements
- Docker
- uv

## MongoDB Database

Create the following files in db/secrets/ to insert password & username:
- db_root_password.txt
- db_root_username.txt

Run `docker compose up` in db/

## FastAPI

Run `uv run fastapi run main.py` in backend/src/

### Endpoints

Members
- /members | GET
- /member/{id} | GET, POST, UPDATE, DELETE

id
firstName
?middleName
lastName
preferredName
mainEmail
?secondaryEmail
lastUpdated
lastUpdatedResponsible
?managerId
commencementDate
?endDate
?contractStartDate
?contractEndDate
?payRate
?payFrequency
?employmentType
?arrangementType
active

- /teams | GET, POST
- /teams/{parent_id} | GET
- /team/{id} | GET, UPDATE, DELETE
- /platforms | GET, POST
- /platform/{id} | GET, UPDATE, DELETE
- /contact_methods/{member_id} | GET, POST
- /contact_method/ | UPDATE, DELETE

Reader & writer credentials are required and must only be used at the API level.