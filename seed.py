from app import app
from models import db, Hero, Power, HeroPower

with app.app_context():
    db.drop_all()
    db.create_all()

    hero_1 = Hero(name="Elara Voss", super_name="Quantum Girl")
    hero_2 = Hero(name="Damian Cross", super_name="Shadow Walker")
    power_1 = Power(name="manipulating quantum fields", description="Can manipulate quantum fields, allowing her to phase through solid matter, alter probabilities in her favor, and briefly exist in multiple places at once. At higher focus, she can distort time for herself and nearby objects, making them appear to slow down or speed up.")
    power_2 = Power(name="shadow manipulation and teleportation", description="Can manipulate shadows, bending them to create weapons, shields, or creatures of darkness. Able to merge with shadows to become invisible in dim light and teleport through them over short distances. His powers work best in low-light environments but weaken in direct sunlight.")

    db.session.add_all([hero_1, hero_2, power_1, power_2])
    db.session.commit()

    hero_power_1 = HeroPower(strength="Strong", hero_id=hero_1.id, power_id=power_2.id)
    hero_power_2 = HeroPower(strength="Strong", hero_id=hero_2.id, power_id=power_1.id)
    db.session.add_all([hero_power_1, hero_power_2])
    db.session.commit()
    
    print("Done seeding data")