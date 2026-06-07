# Space Agency Database (SpaceDB)

A **NASA-level** Flask web application for exploring space missions, spacecraft, and celestial bodies. Built with modern responsive design, animations, and comprehensive database models.

## Features

### Core Features (from PDF)
✓ **Mission Management** — Browse, filter, and view detailed mission information including objectives, status, and staff  
✓ **Space Agencies** — Track multiple agencies conducting missions  
✓ **Spacecraft Tracking** — Monitor spacecraft types, launch dates, and missions  
✓ **Celestial Body Explorer** — Discover observed celestial bodies with distances and descriptions  
✓ **Staff Directory** — View mission staff and their roles  
✓ **Mission-Staff Relations** — Track which staff members participate in which missions  

### Enhanced Features
✓ **Dashboard** — Real-time statistics and mission analytics  
✓ **Celestial Explorer** — Interactive gallery of celestial bodies  
✓ **Responsive Design** — Works seamlessly on desktop, tablet, and mobile  
✓ **NASA-Inspired UI** — Professional dark theme with blue/red accent colors  
✓ **Smooth Animations** — AOS (Animate On Scroll) for modern UX  
✓ **Secure Authentication** — Password hashing with Werkzeug  
✓ **Search Functionality** — Find missions quickly  

## Quick Start

### 1. Clone & Setup

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 2. Seed Database

```powershell
.venv\Scripts\python.exe seed_data.py
```

Sample credentials:
- Email: `admin@example.com`
- Password: `password`

### 3. Run Application

```powershell
.venv\Scripts\python.exe run.py
```

Visit **http://127.0.0.1:5000** in your browser.

## Project Structure

```
Space_Exploration/
├── app/
│   ├── __init__.py          # App factory
│   ├── models.py            # SQLAlchemy models (User, Mission, Agency, etc.)
│   ├── views.py             # Main routes (home, missions, dashboard, celestial)
│   ├── auth.py              # Authentication routes (login, signup, logout)
│   ├── static/
│   │   ├── style.css        # NASA-inspired dark theme with animations
│   │   └── script.js        # Client-side functionality
│   └── templates/
│       ├── base.html        # Base layout with navbar
│       ├── home.html        # Landing page with hero section
│       ├── dashboard.html   # Statistics and analytics
│       ├── missions.html    # Mission cards grid
│       ├── mission_detail.html  # Detailed mission view with tables
│       ├── celestial.html   # Celestial bodies explorer
│       ├── celestial_detail.html # Celestial body details
│       ├── login.html       # User login
│       └── sign_up.html     # User registration
├── run.py                   # Entry point
├── seed_data.py             # Database seeder with sample data
├── requirements.txt         # Python dependencies
├── README.md                # This file
└── .gitignore               # Git ignore rules
```

## Database Models

| Model | Fields | Purpose |
|-------|--------|---------|
| **User** | id, email, password, first_name | User accounts |
| **Agency** | id, name | Space agencies |
| **Mission** | id, name, objective, status, agency_id | Space missions |
| **Spacecraft** | id, name, type, launch_date, mission_id, celestial_body_id | Vehicles |
| **CelestialBody** | id, name, distance, description, wikipedia_link | Observed bodies |
| **Staff** | id, name, role | Mission personnel |
| **Partake** | mission_id, staff_id | Mission-staff relationships |

## Pages & Routes

| Route | Page | Purpose |
|-------|------|---------|
| `/` | Home | Landing page with hero & stats |
| `/dashboard` | Dashboard | Mission analytics & overview |
| `/missions` | Missions | Browse all missions (card grid) |
| `/mission_detail` | Mission Detail | Full mission info with tables |
| `/celestial` | Celestial Explorer | Browse celestial bodies |
| `/celestial/<id>` | Celestial Detail | Celestial body details + observing spacecraft |
| `/add` | Add Mission | Create new mission |
| `/login` | Login | User authentication |
| `/sign-up` | Sign Up | User registration |
| `/logout` | Logout | User logout |
| `/search` | Search | Mission search API |

## Technologies Used

- **Backend**: Flask 3.1, Flask-SQLAlchemy 3.1, Flask-Login 0.6
- **Database**: SQLite (database.db)
- **Frontend**: Bootstrap 4.5, Animate.css, AOS (Animate On Scroll)
- **Security**: Werkzeug password hashing
- **Version Control**: Git

## Design Highlights

### NASA-Inspired Theme
- Deep blue background (`#000814`) matching space
- NASA red accents (`#E74C3C`) for CTAs
- Professional sans-serif typography
- Glassmorphism cards with backdrop blur

### Responsive Breakpoints
- Desktop: Full layout
- Tablet (≤992px): Adjusted hero & font sizes
- Mobile (≤576px): Compact nav, stacked cards

### Animations & Effects
- Hero section parallax float effect
- Starfield twinkling background
- AOS fade-in/zoom effects on scroll
- Card hover lift animations
- Smooth transitions on all interactive elements

## Tables Preserved from PDF

All database tables and relationships from the PDF specification are maintained:
- ✓ User table with authentication
- ✓ Agency table for mission organizations
- ✓ Mission table with objectives and status
- ✓ Spacecraft table with launch dates and types
- ✓ CelestialBody table with distances and descriptions
- ✓ Staff table with roles
- ✓ Partake junction table for many-to-many relationships

## Git Repository

Repository initialized with comprehensive initial commit including all features, models, views, templates, and styles.

To push to remote:

```bash
git remote add origin <your-github-url>
git push -u origin main
```

## Future Enhancements

- [ ] REST API endpoints for external integrations
- [ ] User roles & permissions (Admin, Scientist, Public)
- [ ] Mission timeline visualization
- [ ] Real-time mission status updates
- [ ] Image uploads for missions/agencies
- [ ] Comment/notes system on missions
- [ ] Favorites & bookmarks
- [ ] Advanced filtering & sorting
- [ ] Export mission data (PDF, CSV)
- [ ] CI/CD pipeline (GitHub Actions)

## Development Notes

- Password minimum: 6 characters
- Debug mode is OFF in production (run.py)
- Database resets when running seed_data.py
- All passwords are hashed using Werkzeug PBKDF2

---

**SpaceDB** — *Advancing space exploration through data* 🚀
