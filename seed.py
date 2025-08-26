
from datetime import datetime, timedelta, timezone
from app.database import SessionLocal, engine, Base
from app.schemas import LeadIn
from app.crud import create_lead

Base.metadata.create_all(bind=engine)
db = SessionLocal()
now = datetime.now(timezone.utc)
client = "client_wisely_demo"

samples = [
    LeadIn(owner_client_id=client, source="craigslist", url="https://example.com/lead1",
           title="Need lawn cleanup today", body="Front and side yard", category="landscaping",
           lat=33.448, lng=-112.074, contact_phone="555-1111", posted_at_utc=now - timedelta(hours=6)),
    LeadIn(owner_client_id=client, source="offerup", url="https://example.com/lead2",
           title="Garage junk haul", body="Couch and boxes", category="junk",
           lat=33.5, lng=-112.05, contact_email="lead@example.com", posted_at_utc=now - timedelta(hours=26)),
    LeadIn(owner_client_id=client, source="fb_group", url="https://example.com/lead3",
           title="Move-out clean", body="2-bed apartment", category="cleaning",
           lat=33.41, lng=-112.02, contact_phone="555-7777", posted_at_utc=now - timedelta(days=2)),
]
for s in samples: create_lead(db, s)
db.close()
print("Seeded 3 sample leads for owner_client_id=client_wisely_demo")
