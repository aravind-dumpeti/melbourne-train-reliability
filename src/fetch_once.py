import os, requests, pandas as pd
from dotenv import load_dotenv
from google.transit import gtfs_realtime_pb2

load_dotenv()
URL = "https://api.opendata.transport.vic.gov.au/opendata/public-transport/gtfs/realtime/v1/metro/trip-updates"
r = requests.get(URL, headers={"KeyID": os.environ["PTV_API_KEY"]}, timeout=30)
print("Status:", r.status_code)
r.raise_for_status()

feed = gtfs_realtime_pb2.FeedMessage()
feed.ParseFromString(r.content)

rows = []
for e in feed.entity:
    if not e.HasField("trip_update"):
        continue
    tu = e.trip_update
    for s in tu.stop_time_update:
        rows.append({
            "feed_time": feed.header.timestamp,
            "trip_id": tu.trip.trip_id,
            "route_id": tu.trip.route_id,
            "start_date": tu.trip.start_date,
            "stop_id": s.stop_id,
            "stop_sequence": s.stop_sequence,
            "arrival_time": s.arrival.time if s.HasField("arrival") else None,
            "arrival_delay": s.arrival.delay if s.HasField("arrival") else None,
        })

df = pd.DataFrame(rows)
print(len(df), "rows")
print(df.head(10))
df.to_csv("data/sample_trip_updates.csv", index=False)
print("Saved to data/sample_trip_updates.csv")
