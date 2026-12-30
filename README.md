# Flask Community Blog

A small community blog built with Flask. Visitors can browse articles, categories, and discussions without an account. Signed-in users can write articles, add optional images, and join discussions with comments.

## Features

- Public home page, article list, and category browsing
- Sign-up and login with Flask-Login
- Create, edit, and delete article routes for signed-in users
- Category selection when writing an article
- Image uploading for articles, with images displayed alongside article content
- Public article discussions, with signed-in users able to add, edit, and delete their comments
- Responsive pages styled with HTML and CSS

## Built with

- Python and Flask
- Flask-SQLAlchemy and Flask-Migrate
- Flask-Login and Flask-Bcrypt
- MySQL with PyMySQL
- Jinja templates and CSS

## Setup

These steps use PowerShell on Windows.

1. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install the project packages listed in `requirements.txt`:

   ```powershell
   pip install -r requirements.txt
   ```

3. Create a MySQL database named `blog_db`.

4. Create `blueprints/.env` with your own database credentials and a private secret key:

   ```env
   DATABASE_URL=mysql+pymysql://YOUR_USER:YOUR_PASSWORD@localhost:3306/blog_db
   SECRET_KEY=replace-with-a-long-random-value
   ```

   Keep this file private. The repository `.gitignore` excludes `.env` files.

5. Create the `user` and `category` tables before applying the current migration. The existing migration creates the article table and its foreign keys, but it assumes these two tables already exist:

   ```sql
   USE blog_db;

   CREATE TABLE `user` (
       uid INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
       username VARCHAR(100) NOT NULL,
       password VARCHAR(200) NOT NULL,
       email VARCHAR(200)
   );

   CREATE TABLE category (
       cid INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
       name VARCHAR(100) NOT NULL
   );
   ```

6. Add the categories that should appear in the article form. For example:

   ```sql
   INSERT INTO category (name) VALUES
       ('Programming'), ('Sports'), ('Technology'), ('Gaming'),
       ('Education'), ('Lifestyle'), ('Others');
   ```

7. Create an `uploads` folder inside `blueprints/static/` for storing uploaded article images:

   ```text
   blueprints/
       static/
           uploads/
   ```

   This folder is used to save uploaded images. The uploaded images themselves are excluded from GitHub, so each local installation should have its own uploads folder.

8. Apply the database migrations and start the app:

   ```powershell
   flask --app run:flask_app db upgrade
   python run.py
   ```

Open `http://127.0.0.1:5000/` in your browser.

## Project layout

- `blueprints/auth/` — sign-up, login, and logout
- `blueprints/home/` — public home page
- `blueprints/articles/` — article model, routes, and templates
- `blueprints/comments/` — comment model, routes, and templates
- `blueprints/categories/` — category model and browsing routes
- `blueprints/templates/` — shared page layout
- `blueprints/static/` — CSS and static files, including the uploads folder for article images
- `migrations/` — Flask-Migrate database revisions

## Project description

A Flask community blog where visitors browse articles by category and read discussions, while signed-in users can write posts, upload images, and comment.
