from fastapi import FastAPI
from typing import Literal

app = FastAPI()

@app.get('/')
def home():
    return {'message': 'Automobile Sales AI Agent is running!'}


vehicles = [
    {
        "id": 1,
        "brand": "Toyota",
        "model": "RAV4",
        "year": 2024,
        "price": 32000,
        "vehicle_type": "SUV",
        "color": "black",
        "fuel_type": "hybrid"
    },
    {
        "id": 2,
        "brand": "Honda",
        "model": "Civic",
        "year": 2023,
        "price": 25000,
        "vehicle_type": "Sedan",
        "color": "white",
        "fuel_type": "petrol"
    },
    {
        "id": 3,
        "brand": "Tesla",
        "model": "Model Y",
        "year": 2025,
        "price": 34000,
        "vehicle_type": "SUV",
        "color": "red",
        "fuel_type": "ev"
    }
]


@app.get("/vehicles")
def get_vehicles(
    max_budget: float | None = None,
    vehicle_type: Literal["SUV", "Sedan", "Hatchback", "Coupe", "Pickup Truck", "Minivan"] | None = None,
    model_year: Literal[2020, 2021, 2022, 2023, 2024, 2025, 2026] | None = None,
    color: Literal["black", "white", "silver", "grey", "red", "blue", "green"] | None = None,
    fuel_type: Literal["diesel", "petrol", "ev", "hybrid"] | None = None
):
    matching_vehicles = []

    for vehicle in vehicles:
        if (
            (max_budget is None or vehicle["price"] <= max_budget)
            and
            (vehicle_type is None or vehicle["vehicle_type"] == vehicle_type)
            and
            (model_year is None or vehicle["year"] == model_year)
            and
            (color is None or vehicle["color"] == color)
            and
            (fuel_type is None or vehicle["fuel_type"] == fuel_type)
        ):
            matching_vehicles.append(vehicle)

    return {
    "total_results": len(matching_vehicles),
    "vehicles": matching_vehicles
}