# PhotoVideo Sharing App

A simple social app built with FastAPI + Streamlit where users can:

- Sign up / log in with JWT auth
- Upload photos and videos
- Store media files on ImageKit
- View a social feed
- Delete their own posts

## Tech Stack

- FastAPI
- FastAPI Users (JWT auth)
- SQLAlchemy (async) + SQLite
- ImageKit Python SDK
- Streamlit

## Project Structure

```text
PhotoVideoSharing_APP/
├── app/
│   ├── app.py
│   ├── db.py
│   ├── users.py
│   ├── images.py
│   └── schemas.py
├── frontend.py
├── main.py
├── requirements.txt
└── README.md
```

## Environment Variables

Create a `.env` file in the project root:

```env
IMAGEKIT_PRIVATE_KEY=your_private_key
IMAGEKIT_PUBLIC_KEY=your_public_key
IMAGEKIT_URL=https://ik.imagekit.io/your_imagekit_id
```

## Install Dependencies
--> pyproject.toml

### Using uv (recommended)

```bash
uv venv
uv pip install -r requirements.txt
```

### Using pip

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run The App

Run backend (terminal 1):

```bash
uv run python main.py
```

Run frontend (terminal 2):

```bash
uv run streamlit run frontend.py
```

- API: `http://localhost:8000`
- Frontend: `http://localhost:8501`

## Main Routes

- `POST /auth/register`
- `POST /auth/jwt/login`
- `POST /upload`
- `GET /feed`
- `DELETE /posts/{post_id}`

## Notes

- Keep `.env` out of git.
- If SQLite schema changes, recreate `app.db` or run a migration.
