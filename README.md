# PostCare

**Automated SMS aftercare messaging for med spas & tattoo studios.**

PostCare sends scheduled aftercare instructions to clients after procedures, reducing bad reviews caused by client anxiety and improving recovery outcomes.

## Features

- **6 Pre-Built Aftercare Sequences**: Botox, Dermal Filler, Microblading, Tattoo, Laser Treatment, Hair Transplant
- **Panic Button**: Every message includes "Reply HELP" — flags the client and alerts the practitioner instantly
- **Web Dashboard**: View active journeys, flagged concerns, and manage clients
- **Twilio SMS Integration**: Reliable message delivery with webhook support for inbound replies
- **Scheduler**: Automatically sends messages at the right intervals (30min, 24h, 72h, etc.)

## Quick Start

```bash
cd app

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your Twilio credentials

# Run
python main.py
```

Access the dashboard at `http://localhost:8000`

## Project Structure

```
postcare/
├── app/                          # Main application
│   ├── main.py                   # FastAPI entry point + scheduler
│   ├── requirements.txt          # Python dependencies
│   ├── .env.example              # Environment template
│   ├── api/
│   │   └── routes.py             # REST API endpoints
│   ├── models/
│   │   └── database.py           # SQLAlchemy models (SQLite)
│   ├── services/
│   │   ├── sms.py                # Twilio SMS integration
│   │   ├── scheduler.py          # Message scheduling
│   │   └── default_templates.py  # 6 aftercare sequences
│   └── static/                   # Dashboard UI
├── landing/
│   └── index.html                # Marketing landing page
├── outreach/
│   ├── templates.md              # Cold DM templates
│   └── prospects.md              # Target prospect list
└── competitor-report.md          # Market research
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `TWILIO_ACCOUNT_SID` | Your Twilio Account SID |
| `TWILIO_AUTH_TOKEN` | Your Twilio Auth Token |
| `TWILIO_PHONE_NUMBER` | Your Twilio phone number (E.164 format) |
| `DATABASE_URL` | SQLite connection string (default: `sqlite+aiosqlite:///./aftercare.db`) |
| `HOST` | Server host (default: `0.0.0.0`) |
| `PORT` | Server port (default: `8000`) |

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Dashboard UI |
| `/health` | GET | Health check |
| `/api/dashboard` | GET | Dashboard stats |
| `/api/journeys` | GET | List all journeys |
| `/api/journeys/start` | POST | Start new aftercare journey |
| `/api/journeys/{id}/pause` | POST | Pause a journey |
| `/api/journeys/{id}/resume` | POST | Resume a journey |
| `/api/procedures` | GET | List procedures + message templates |
| `/api/webhook/sms` | POST | Twilio inbound SMS webhook |

## Aftercare Sequences

Each procedure has a carefully crafted message sequence:

| Procedure | Messages | Timeline |
|-----------|----------|----------|
| Botox | 4 messages | 30min → 2 weeks |
| Dermal Filler | 5 messages | 30min → 2 weeks |
| Microblading | 5 messages | 1hr → 4 weeks |
| Tattoo | 5 messages | 2hr → 2 weeks |
| Laser Treatment | 4 messages | 30min → 2 weeks |
| Hair Transplant | 7 messages | 1hr → 3 months |

## License

MIT
