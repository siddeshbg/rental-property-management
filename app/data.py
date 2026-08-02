from app.models import Property

properties = [
    Property(
        id=1,
        name="Bellandur Commercial",
        city="Bengaluru"
    ),
    Property(
        id=2,
        name="Pitrukrupa",
        city="Bengaluru"
    )
]

units = [
    {
        "id": 1,
        "property_id": 1,
        "name": "Basement - 1",
        "floor": "Basement",
        "status": "Occupied"
    },
    {
        "id": 2,
        "property_id": 1,
        "name": "Ground Floor - 1",
        "floor": "Ground Floor",
        "status": "Vacant"
        
    },
    {
        "id": 3,
        "property_id": 2,
        "name": "Ground Floor",
        "floor": "Ground Floor",
        "status": "Occupied"
    },
    {
        "id": 4,
        "property_id": 2,
        "name": "First Floor",
        "floor": "First Floor",
        "status": "Occupied"
    }

]