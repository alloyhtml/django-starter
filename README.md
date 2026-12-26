# Django starter with Alloy CSS

A small task list in Django, styled with [Alloy CSS](https://alloyhtml.com).

There's no JavaScript and no build step. The "New task" dialog is a `<dialog>`, each row's menu is a popover, and every action is a plain form post with Django's CSRF token, so it all works with JavaScript turned off. It pairs well with htmx if you add it later.

A walkthrough of what's in here: [alloyhtml.com/articles/django-css-without-build](https://alloyhtml.com/articles/django-css-without-build/).

## Run it

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open http://localhost:8000. The first migration adds three sample tasks. Run the tests with `python manage.py test`.

## What's where

| File | What it holds |
|---|---|
| `templates/base.html` | The page shell, with the three stylesheet links |
| `tasks/templates/tasks/index.html` | The list, the row menus and the dialog |
| `tasks/views.py` | List, add, mark done, delete |
| `tasks/tests.py` | Tests for each of them |

## Using Alloy CSS in your own app

Add these to your base template's `<head>`:

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@alloyhtml/css@1/dist/alloy.min.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@alloyhtml/css@1/dist/fonts/fonts.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@alloyhtml/css@1/dist/themes/dark.min.css" media="(prefers-color-scheme: dark)">
```

Every class is in the [docs](https://alloyhtml.com/docs). If an AI writes your templates, point it at [alloyhtml.com/llms.txt](https://alloyhtml.com/llms.txt), and check what it wrote with:

```
npx @alloyhtml/css check templates/ tasks/templates/
```

## License

MIT
