from app import create_app, db
from app.models import Agency, Mission, Spacecraft, CelestialBody, Staff, Partake, User
from datetime import date
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():
    # clear existing
    db.drop_all()
    db.create_all()

    nasa = Agency(name='NASA')
    esa = Agency(name='ESA')
    db.session.add_all([nasa, esa])
    db.session.commit()

    mission1 = Mission(name='Apollo 11', objective='Moon landing', status='Completed', agency_id=nasa.id)
    mission2 = Mission(name='Mars Explorer', objective='Study Mars', status='Planned', agency_id=esa.id)
    db.session.add_all([mission1, mission2])
    db.session.commit()

    celestial1 = CelestialBody(name='Moon', detailed_description="Earth's satellite", wikipedia_link='https://en.wikipedia.org/wiki/Moon', celestial_distance=384400)
    celestial2 = CelestialBody(name='Mars', detailed_description='The red planet', wikipedia_link='https://en.wikipedia.org/wiki/Mars', celestial_distance=225000000)
    db.session.add_all([celestial1, celestial2])
    db.session.commit()

    craft1 = Spacecraft(name='Eagle', type='Lander', launch_date=date(1969,7,16), mission_id=mission1.id, celestial_body_id=celestial1.id)
    craft2 = Spacecraft(name='Mars Orbiter', type='Orbiter', launch_date=None, mission_id=mission2.id, celestial_body_id=celestial2.id)
    db.session.add_all([craft1, craft2])
    db.session.commit()

    staff1 = Staff(name='Neil Armstrong', role='Commander')
    staff2 = Staff(name='Buzz Aldrin', role='Lunar Module Pilot')
    db.session.add_all([staff1, staff2])
    db.session.commit()

    p1 = Partake(mission_id=mission1.id, staff_id=staff1.id)
    p2 = Partake(mission_id=mission1.id, staff_id=staff2.id)
    db.session.add_all([p1, p2])
    db.session.commit()

    admin = User(email='admin@example.com', first_name='Admin', password=generate_password_hash('password'))
    db.session.add(admin)
    db.session.commit()

    print('Seeded database with sample data (passwords hashed)')
