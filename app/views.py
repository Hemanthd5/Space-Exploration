from flask import Blueprint, render_template, request, redirect, url_for, jsonify, flash
from .models import Agency, Mission, Spacecraft, CelestialBody, Staff, Partake
from . import db
from sqlalchemy import func
from flask_login import login_required, current_user

views = Blueprint('views', __name__)


@views.route('/')
def home():
    missions_count = Mission.query.count()
    agencies_count = Agency.query.count()
    spacecraft_count = Spacecraft.query.count()
    celestial_count = CelestialBody.query.count()
    return render_template('home.html', missions=missions_count, agencies=agencies_count, spacecraft=spacecraft_count, celestial=celestial_count)


@views.route('/dashboard')
def dashboard():
    missions_count = Mission.query.count()
    agencies_count = Agency.query.count()
    spacecraft_count = Spacecraft.query.count()
    celestial_count = CelestialBody.query.count()
    completed = Mission.query.filter_by(status='Completed').count()
    planned = Mission.query.filter_by(status='Planned').count()
    ongoing = Mission.query.filter_by(status='Ongoing').count()
    return render_template('dashboard.html', missions=missions_count, agencies=agencies_count, spacecraft=spacecraft_count, celestial=celestial_count, completed=completed, planned=planned, ongoing=ongoing)


@views.route('/celestial')
def celestial_explorer():
    celestials = CelestialBody.query.all()
    return render_template('celestial.html', celestials=celestials)


@views.route('/celestial/<int:cid>')
def celestial_detail(cid):
    celestial = CelestialBody.query.get(cid)
    if not celestial:
        return redirect(url_for('views.celestial_explorer'))
    spacecraft = Spacecraft.query.filter_by(celestial_body_id=cid).all()
    return render_template('celestial_detail.html', celestial=celestial, spacecraft=spacecraft)


@views.route('/missions', methods=['GET', 'POST'])
def missions():
    # allow filtering by agency (form) or by status (query string)
    category = request.form.get('number', type=int)
    status = request.args.get('status')
    if status:
        missions = Mission.query.filter_by(status=status).all()
    elif category:
        missions = Mission.query.filter_by(agency_id=category).all()
    else:
        missions = Mission.query.all()
    return render_template('missions.html', missions=missions)


@views.route('/mission_detail', methods=['POST'])
def mission_detail():
    mission_name = request.form.get('mission')
    mission = Mission.query.filter_by(name=mission_name).first()
    if not mission:
        return redirect(url_for('views.missions'))
    spacecraft = Spacecraft.query.filter_by(mission_id=mission.id).first()
    celestial = None
    if spacecraft and spacecraft.celestial_body_id:
        celestial = CelestialBody.query.get(spacecraft.celestial_body_id)
    staff_links = Partake.query.filter_by(mission_id=mission.id).all()
    staff = [Staff.query.get(s.staff_id) for s in staff_links]
    return render_template('mission_detail.html', missions=mission, spacecraft=spacecraft, celestial=celestial, staff=staff)


@views.route('/search')
def search():
    mission_list = [m.name for m in Mission.query.all()]
    query = request.args.get('query')
    results = []
    if query:
        results = [item for item in mission_list if query.lower() in item.lower()]
    return jsonify(results=results)


@views.route('/add', methods=['GET', 'POST'])
def add():
    # only admin users can add missions
    if not current_user.is_authenticated or getattr(current_user, 'role', '') != 'admin':
        flash('Only administrators can add missions.', category='error')
        return redirect(url_for('views.home'))

    if request.method == 'POST':
        mission_name = request.form.get('name')
        agency_name = request.form.get('agency')
        status = request.form.get('status')
        objective = request.form.get('objective')
        agency = Agency.query.filter_by(name=agency_name).first()
        if not agency:
            agency = Agency(name=agency_name)
            db.session.add(agency)
            db.session.commit()
        new_mission = Mission(name=mission_name, agency_id=agency.id, status=status, objective=objective)
        db.session.add(new_mission)
        db.session.commit()
        flash('Mission added.', category='info')
        return redirect(url_for('views.missions'))
    return render_template('add.html')


@views.route('/about')
def about():
    # list scientists (staff with role containing 'Scientist' or 'Researcher')
    scientists = Staff.query.filter(Staff.role.ilike('%scient%') | Staff.role.ilike('%research%')).all()
    return render_template('about.html', scientists=scientists)


@views.route('/staff/<int:sid>')
def staff_detail(sid):
    s = Staff.query.get(sid)
    if not s:
        return jsonify({'error': 'not found'}), 404
    return jsonify({'id': s.id, 'name': s.name, 'role': s.role, 'bio': s.bio or ''})
