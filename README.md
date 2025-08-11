# 🦹‍♀️ Superheroes API
This project is a flask based RESTful API, designed to manage superheroes, their powers and their associations. It provides endpoints to create, read, update, and delete superheroes and their powers.

## ⚙️ Setup Instructions

### 1. clone the repository 
```shell
git clone git@github.com:Moringa-SDF-PT10/superheroes-marion-maghanga.git
```

### 2. Create and Activate Virtual Environment
```bash
pipenv install
pipenv shell
```

### 3. Set Up the Database
```bash
Step 1
Initialize migrations:

flask db init
```
```bash
step 2
Run migrations:

flask db migrate -m "Initial migration"
flask db upgrade
```

### 4. Seed the Database
```bash
python seed.py
```

### 5. Run the Application
```bash
flask run

The API will be available at:
http://127.0.0.1:5555
```


### Models And Their Relationships
1. **Hero**

- has many Power through HeroPower

2. **Power**

- has many Hero through HeroPower

- has many HeroPower

3. **HeroPower**

- belongs to a Hero and a Power

- cascade deletes enabled

### Validations
- **Power**

    - the description must be present and at least 20 characters long

- **HeroPower**

    - strength must be one of: "Strong", "Weak", "Average"

### Routes
- **GET /heroes**

    Returns a list of all heroes

- **GET /heroes/:id**

    Returns hero details with powers

- **GET /powers**

    Returns all powers:

- **GET /powers/:id**

    Returns a single power

- **PATCH /powers/:id**

    Updates a power’s description

- **POST /hero_powers**

    Creates a new hero-power association


## Technologies Used
- Python 3

- Flask

- Flask-Migrate

- Flask-SQLAlchemy

- SQLite

## 👩‍💻 Author
**Marion Saru Maghanga**
