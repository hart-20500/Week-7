cd /workspaces/Week-7/workshop
cat << 'EOF' > src/models.py
import json
from dataclasses import dataclass


@dataclass
class Ride:
    PULocationID: int
    DOLocationID: int
    trip_distance: float
    total_amount: float
    tpep_pickup_datetime: int  # epoch milliseconds


def ride_from_row(row):
    return Ride(
        PULocationID=int(row['PULocationID']),
        DOLocationID=int(row['DOLocationID']),
        trip_distance=float(row['trip_distance']),
        total_amount=float(row['total_amount']),
        tpep_pickup_datetime=int(row['tpep_pickup_datetime'].timestamp() * 1000),
    )


def ride_deserializer(data):
    json_str = data.decode('utf-8')
    ride_dict = json.loads(json_str)
    return Ride(**ride_dict)
EOF
clear
find /workspaces/Week-7 -maxdepth 4 -not -path "*/.venv/*" -not -path "*/.git/*" -iname "*model*" -exec printf '[%s]\n' {} \;
.venv/bin/python -c "import sys; sys.path.insert(0,'src'); from models import Ride, ride_from_row, ride_deserializer; print('models.py OK')"