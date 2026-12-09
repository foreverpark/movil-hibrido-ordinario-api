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
