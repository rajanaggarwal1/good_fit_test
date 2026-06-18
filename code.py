import math
import pandas as pd


CURRENT_LAT = 32.7767
CURRENT_LON = -96.7970

HOME_LAT = 29.4241
HOME_LON = -98.4936

MAX_WEIGHT = 44000
MIN_RATE_PER_MILE = 2.0

ALLOWED_TRAILERS = {"Hotshot", "Gooseneck"}


def haversine(lat1, lon1, lat2, lon2):
    R = 3958.8  # miles

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return R * c


print("Loading loads sheet...")
df = pd.read_excel(
    "cinesis_good_fit_test_clean.xlsx",
    sheet_name="Loads"
)

print(f"Found {len(df)} loads.\n")

results = []

for _, row in df.iterrows():

    load_id = row["Load ID"]

    print(f"Processing Load {load_id}")

    # Filter trailer type
    if row["Trailer"] not in ALLOWED_TRAILERS:
        print(
            f"Skipping {load_id}: incompatible trailer "
            f"({row['Trailer']})"
        )
        continue

    # Filter weight
    if row["Weight"] > MAX_WEIGHT:
        print(
            f"Skipping {load_id}: weight exceeds limit."
        )
        continue

    # Skip incomplete rows
    if (
        str(row["Price ($)"]) == "MISSING"
        or str(row["Dest Lat"]) == "MISSING"
    ):
        print(
            f"Skipping {load_id}: missing data."
        )
        continue

    price = float(row["Price ($)"])

    print(f"Calculating distances for {load_id}...")

    deadhead_to_origin = haversine(
        CURRENT_LAT,
        CURRENT_LON,
        row["Origin Lat"],
        row["Origin Lon"],
    )

    loaded_miles = haversine(
        row["Origin Lat"],
        row["Origin Lon"],
        float(row["Dest Lat"]),
        float(row["Dest Lon"]),
    )

    deadhead_home = haversine(
        float(row["Dest Lat"]),
        float(row["Dest Lon"]),
        HOME_LAT,
        HOME_LON,
    )

    total_miles = (
        deadhead_to_origin
        + loaded_miles
        + deadhead_home
    )

    effective_rate = price / total_miles

    print(
        f"Load {load_id}: Effective RPM = "
        f"{round(effective_rate,3)}"
    )

    if effective_rate >= MIN_RATE_PER_MILE:
        print(f"Accepted {load_id}\n")

        results.append(
            {
                "Load ID": load_id,
                "Effective Rate/Mile": round(
                    effective_rate,
                    3
                ),
            }
        )
    else:
        print(
            f"Rejected {load_id}: RPM below minimum.\n"
        )


print("\nRanking eligible loads...")

results = sorted(
    results,
    key=lambda x: x["Effective Rate/Mile"],
    reverse=True,
)

top_3 = results[:3]

print("\nTop 3 Loads:")

for rank, load in enumerate(top_3, start=1):
    print(
        f"{rank}. {load['Load ID']} "
        f"(RPM = {load['Effective Rate/Mile']})"
    )