from fastapi import APIRouter
from app.schemas.tour import Tour
from app.database import tour_collection

router = APIRouter(
    prefix="/tours",
    tags=["Tours"]
)

@router.post("/")
async def create_tour(tour: Tour):
    tour_dict = tour.model_dump()

    result = await tour_collection.insert_one(tour_dict)

    return {
        "message": "Тур успешно создан",
        "id": str(result.inserted_id)
    }

@router.get("/")
async def get_all_tours():
    tours = []

    async for tour in tour_collection.find():
        tour["_id"] = str(tour["_id"])
        tours.append(tour)

        return tours