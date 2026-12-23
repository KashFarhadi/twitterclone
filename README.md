## Welcome to Django! TwitterClone
Make Tweets and follow your friends just like in twitter but without all the bloatware and with cooler people.

### Completed by
Kash Farhadi

## Run it
Needs Python 3.13 and [Pipenv](https://pipenv.pypa.io/).

```sh
pipenv sync --dev
pipenv run python manage.py migrate
pipenv run python manage.py createsuperuser
pipenv run python manage.py runserver
```

Open http://127.0.0.1:8000/ (admin page: http://127.0.0.1:8000/admin/). For local use only: `DEBUG` is on and the secret key is in the repository.

- No database is committed; `migrate` creates an empty `db.sqlite3`.
- Create your app account at `/signup/`. A superuser made with `createsuperuser` has no Twitter profile and is only for `/admin/`.
