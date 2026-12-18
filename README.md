# Flask Git Assignment

Advanced Git & GitHub workflow assignment using Ubuntu/WSL, SSH (`ed25519`), Flask, and MongoDB integration.

## Repository Link
https://github.com/srivastava938/flask-git-assignment

## Tasks Completed
- **Task 1:** SSH key setup, repo cloning, initial `app.py` & `data.json` on `srivastava938`, merged to `main`.
- **Task 2:** Updated `data.json` on `main` and `srivastava938_new`, merged and pushed.
- **Task 3:** Parallel branches `master_1` (frontend `templates/todo.html`) and `master_2` (backend `/submittodoitem`), merged into `main`.
- **Task 4:** Sequential commits (`Item ID`, `Item UUID`, `Item Hash`) on `master_1`, merged to `main`, `git reset --soft` + re-commit, and `git rebase main master_1`.

## Project Structure
- `app.py` — Flask app with `/`, `/api`, `/todo`, and `/submittodoitem` routes
- `data.json` — Sample JSON payload
- `templates/todo.html` — Frontend To-Do form
