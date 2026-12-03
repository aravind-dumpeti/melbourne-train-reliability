import pandas as pd

stops = pd.read_csv("data/2/stops.txt", dtype=str)
routes = pd.read_csv("data/2/routes.txt", dtype=str)
rt = pd.read_csv("data/sample_trip_updates.csv", dtype={"stop_id": str, "route_id": str})

print("Lines:", len(routes), "| Stops:", len(stops))
print(routes[["route_id", "route_short_name", "route_long_name"]].head(20))

# Join live data to names
df = rt.merge(stops[["stop_id", "stop_name"]], on="stop_id", how="left")
df = df.merge(routes[["route_id", "route_long_name"]], on="route_id", how="left")
print("\nStop match rate:", round(df["stop_name"].notna().mean() * 100, 1), "%")
print("Route match rate:", round(df["route_long_name"].notna().mean() * 100, 1), "%")

# First finding: average delay by line right now
df["line"] = df["route_long_name"].fillna(df["route_id"].str.split("-").str[-1].str.strip(":"))
summary = (df.groupby("line")["arrival_delay"]
             .agg(avg_delay_min=lambda s: round(s.mean() / 60, 2), stops="count")
             .sort_values("avg_delay_min", ascending=False))
print("\nAverage delay by line (this snapshot):")
print(summary)
