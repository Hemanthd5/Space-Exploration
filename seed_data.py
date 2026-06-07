from app import create_app, db
from app.models import Agency, Mission, Spacecraft, CelestialBody, Staff, Partake, User
from datetime import date
from werkzeug.security import generate_password_hash

app = create_app()


def get_agency_map():
    # create any agencies we will reference
    names = ['NASA', 'ESA', 'USSR', 'CSA', 'NASA/ESA/CSA', 'NASA/ESA']
    existing = {a.name: a for a in Agency.query.all()}
    result = {}
    for n in names:
        if n in existing:
            result[n] = existing[n]
        else:
            a = Agency(name=n)
            db.session.add(a)
            result[n] = a
    db.session.commit()
    return result


with app.app_context():
    # clear existing
    db.drop_all()
    db.create_all()

    agency_map = get_agency_map()

    # missions
    missions_data = [
        ('Apollo 11', 'NASA', 'Completed', 'First manned Moon landing.'),
        ('Voyager 1', 'NASA', 'Ongoing', 'Interstellar space probe.'),
        ('Voyager 2', 'NASA', 'Ongoing', 'Interstellar space probe.'),
        ('Curiosity', 'NASA', 'Ongoing', 'Mars rover exploration of Gale Crater.'),
        ('Perseverance', 'NASA', 'Ongoing', 'Mars rover searching for signs of past life.'),
        ('James Webb', 'NASA/ESA/CSA', 'Ongoing', 'Infrared space observatory.'),
        ('Hubble Space Telescope', 'NASA/ESA', 'Ongoing', 'Space telescope for deep space observation.'),
        ('Artemis I', 'NASA', 'Completed', 'Uncrewed test flight around the Moon.'),
        ('Artemis II', 'NASA', 'Planned', 'Crewed lunar flyby mission.'),
        ('Europa Clipper', 'NASA', 'Planned', 'Study Europa to investigate habitability.'),
        ('JUICE', 'ESA', 'Planned', "Study Jupiter and its icy moons."),
        ('Dragonfly', 'NASA', 'Planned', 'Rotorcraft lander to explore Titan.'),
        ('Mars Sample Return', 'NASA/ESA', 'Planned', 'Return samples from Mars to Earth.'),
        ('Rosetta', 'ESA', 'Completed', 'Comet orbiter and lander mission.'),
        ('Sputnik 1', 'USSR', 'Completed', 'First artificial Earth satellite.'),
    ]

    missions = []
    for name, agency_name, status, objective in missions_data:
        agency = agency_map.get(agency_name) or agency_map.get('NASA')
        m = Mission(name=name, agency_id=agency.id, status=status, objective=objective)
        missions.append(m)
    db.session.add_all(missions)
    db.session.commit()

    # simple celestial bodies
    celestial = [
        CelestialBody(name='Moon', detailed_description="Earth's satellite", wikipedia_link='https://en.wikipedia.org/wiki/Moon', celestial_distance=384400),
        CelestialBody(name='Mars', detailed_description='The red planet', wikipedia_link='https://en.wikipedia.org/wiki/Mars', celestial_distance=225000000),
    ]
    db.session.add_all(celestial)
    db.session.commit()

    # create a couple spacecraft and link to missions by name
    look = {m.name: m for m in Mission.query.all()}
    moon = CelestialBody.query.filter_by(name='Moon').first()
    mars = CelestialBody.query.filter_by(name='Mars').first()

    craft1 = Spacecraft(name='Eagle', type='Lander', launch_date=date(1969, 7, 16), mission_id=look['Apollo 11'].id if 'Apollo 11' in look else None, celestial_body_id=moon.id)
    craft2 = Spacecraft(name='Mars Orbiter', type='Orbiter', launch_date=None, mission_id=look['Curiosity'].id if 'Curiosity' in look else None, celestial_body_id=mars.id)
    db.session.add_all([craft1, craft2])
    db.session.commit()

    # staff / scientists
    staff_data = [
        ('Neil Armstrong', 'Astronaut', 'First person to walk on the Moon; Apollo 11 commander.'),
        ('Buzz Aldrin', 'Astronaut', 'Apollo 11 Lunar Module Pilot and second person to walk on the Moon.'),
        ('Katherine Johnson', 'Mathematician', 'NASA mathematician who calculated flight trajectories for early missions.'),
        ('Sally Ride', 'Astronaut', 'First American woman in space; physicist and advocate for STEM.'),
        ('Carl Sagan', 'Astronomer', 'Astronomer and science communicator; popularized astronomy.'),
        ('Mae Jemison', 'Astronaut', 'First Black woman in space; physician and engineer.'),
        ('Marie Curie', 'Scientist', 'Pioneer in radioactivity research and two-time Nobel laureate.'),
    ]
    staff_objs = [Staff(name=n, role=r, bio=b) for n, r, b in staff_data]
    db.session.add_all(staff_objs)
    db.session.commit()

    # create a couple of partake links (assign Neil and Buzz to Apollo 11 if exists)
    ap11 = Mission.query.filter_by(name='Apollo 11').first()
    neil = Staff.query.filter_by(name='Neil Armstrong').first()
    buzz = Staff.query.filter_by(name='Buzz Aldrin').first()
    if ap11 and neil:
        db.session.add(Partake(mission_id=ap11.id, staff_id=neil.id))
    if ap11 and buzz:
        db.session.add(Partake(mission_id=ap11.id, staff_id=buzz.id))
    db.session.commit()

    admin = User(email='admin@example.com', first_name='Admin', password=generate_password_hash('password'), role='admin')
    db.session.add(admin)
    db.session.commit()

    print('Seeded database with sample data (passwords hashed)')
