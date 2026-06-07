from . import db
from flask_login import UserMixin


class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)
    first_name = db.Column(db.String(150), nullable=False)
    role = db.Column(db.String(50), nullable=False, default='user')


class Agency(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    missions = db.relationship('Mission', backref='agency', lazy=True)


class Mission(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    objective = db.Column(db.String(255), nullable=True)
    status = db.Column(db.String(80), nullable=True)
    agency_id = db.Column(db.Integer, db.ForeignKey('agency.id'), nullable=False)
    partakes = db.relationship('Partake', back_populates='mission')


class Spacecraft(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    launch_date = db.Column(db.Date, nullable=True)
    type = db.Column(db.String(100), nullable=True)
    mission_id = db.Column(db.Integer, db.ForeignKey('mission.id'), nullable=True)
    celestial_body_id = db.Column(db.Integer, db.ForeignKey('celestial_body.id'), nullable=True)


class CelestialBody(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False, unique=True)
    detailed_description = db.Column(db.Text, nullable=True)
    wikipedia_link = db.Column(db.String(255), nullable=True)
    celestial_distance = db.Column(db.Float, nullable=True)
    spacecrafts = db.relationship('Spacecraft', backref='celestial', lazy=True)


class Staff(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(255), nullable=False)
    bio = db.Column(db.Text, nullable=True)
    partakes = db.relationship('Partake', back_populates='staff')


class Partake(db.Model):
    mission_id = db.Column(db.Integer, db.ForeignKey('mission.id', ondelete='CASCADE'), primary_key=True)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id', ondelete='CASCADE'), primary_key=True)
    mission = db.relationship('Mission', back_populates='partakes')
    staff = db.relationship('Staff', back_populates='partakes')
