from flask import Flask, request, jsonify, make_response
from flask_migrate import Migrate
from models import db, Hero, Power, HeroPower

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///app.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)
db.init_app(app)


@app.route('/')
def home():
    return make_response({"message": "Hello, welcome to the Superheroes API!"}, 200)


# GET /heroes
@app.route('/heroes', methods=['GET'])
def get_heroes():
    heroes = [hero.to_dict() for hero in Hero.query.all()]
    return jsonify(heroes), 200


# GET /heroes/<id>
@app.route('/heroes/<int:id>', methods=['GET'])
def get_hero(id):
    hero = Hero.query.get(id)
    if not hero:
        return jsonify({"error": "Sorry, hero not found."}), 404
    return jsonify(hero.to_dict_with_powers()), 200


# GET /powers
@app.route('/powers', methods=['GET'])
def get_powers():
    powers = [power.to_dict() for power in Power.query.all()]
    return jsonify(powers), 200


# GET /powers/<id>
@app.route('/powers/<int:id>', methods=['GET'])
def get_power(id):
    power = Power.query.get(id)
    if not power:
        return jsonify({"error": "Sorry, power not found."}), 404
    return jsonify(power.to_dict()), 200


# PATCH /powers/<id>
@app.route('/powers/<int:id>', methods=['PATCH'])
def update_power(id):
    power = Power.query.get(id)
    if not power:
        return jsonify({"error": "Sorry, power not found."}), 404
    data = request.get_json()
    if "description" in data:
        power.description = data["description"]  
    try:
        db.session.commit()
        return jsonify(power.to_dict()), 200
    except ValueError as e:
        db.session.rollback()
        return jsonify({"errors": [str(e)]}), 400


# POST /hero_powers
@app.route('/hero_powers', methods=['POST'])
def create_hero_power():
    data = request.get_json()
    try:
        new_hero_power = HeroPower(
            hero_id=data['hero_id'],
            power_id=data['power_id'],
            strength=data['strength']
        )
        db.session.add(new_hero_power)
        db.session.commit()
        # return hero with all powers much detailed
        return jsonify(new_hero_power.to_dict()), 201
    except (ValueError,KeyError) as e:
        db.session.rollback()
        return jsonify({"errors": [str(e)]}), 400


if __name__ == '__main__':
    app.run(port=5555, debug=True)