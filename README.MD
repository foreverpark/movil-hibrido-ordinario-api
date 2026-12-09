# OrgVehro
[![python](https://img.shields.io/badge/Python-3.15.2-3776AB.svg?style=flat&logo=python&logoColor=white)](https://www.python.org)
[![MongoDB](https://img.shields.io/badge/MongoDB-8.3.17-00ED64.svg?style=flat&logo=mongodb&logoColor=white)](https://www.mongodb.com)

## Requirements
- [Docker](https://www.docker.com/products/docker-desktop/)
- [uv](https://docs.astral.sh/uv/)

## MongoDB Database

1. Create the following files in `db/secrets/` to insert password & username:
- `db_root_password.txt`
- `db_root_username.txt`
2. Fill out the `.env` file. You can use the `.env.example` as reference.
3. Run `docker compose up` in `db/`

(Optional) To use `01-example-init.js.example`, do the following before running the `docker compose up` command:
1. Rename the file to `01-example-init.js`.
2. Follow the instructions to set up salt for FastAPI below.
3. Run `uv run python -c "from backend.auth.password import hash_password; print(hash_password('password123'))"` to generate the hashed password for password123.
4. Paste it into the `HASHED_PASSWORD` variable in the file.
5. This will create 20 users. You'll be able to log in with them by using `firstname.lastname@orgvehro.com` as the e-mail (you can find the names in the file) and `password123` as the password.

## FastAPI

1. Fill out the `.env` file in `backend/src/backend/`, make sure it's consistent with the MongoDB `.env` file. You can use the `.env.example` as reference.
2. Run the command `uv run python -c "import bcrypt; print(bcrypt.gensalt().decode())"`.
3. Paste the output into the `SALT` variable in the `.env` file.
4. Run `uv run fastapi run main.py` in `backend/src/`
