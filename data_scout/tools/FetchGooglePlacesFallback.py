from agency_swarm.tools import BaseTool
from pydantic import Field
from typing import Optional, List, Dict
import os
from dotenv import load_dotenv
import googlemaps

load_dotenv()


class FetchGooglePlacesFallback(BaseTool):
    """
    Use Google Places Text Search to enrich missing fields for businesses.
    Provide a query (e.g., business name + address or name + Oakland) and optional location bias.
    """

    query: str = Field(..., description="Text search query for the place (e.g., 'Cafe XYZ Oakland')")
    lat: Optional[float] = Field(default=None, description="Latitude for location bias")
    lng: Optional[float] = Field(default=None, description="Longitude for location bias")
    radius: int = Field(default=5000, description="Search radius in meters when lat/lng provided")

    def run(self) -> List[Dict]:
        # Step 1: Init client
        api_key = os.getenv("GOOGLE_MAPS_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_MAPS_API_KEY not set in environment")
        gmaps = googlemaps.Client(key=api_key)

        # Step 2: Execute text search
        params = {"query": self.query}
        if self.lat is not None and self.lng is not None:
            params["location"] = (self.lat, self.lng)
            params["radius"] = self.radius

        result = gmaps.places(**params)
        results = result.get("results", [])

        # Step 3: Normalize
        normalized: List[Dict] = []
        for r in results:
            geometry = r.get("geometry", {})
            loc = geometry.get("location", {})
            normalized.append({
                "name": r.get("name"),
                "address": r.get("formatted_address"),
                "latitude": loc.get("lat"),
                "longitude": loc.get("lng"),
                "place_id": r.get("place_id"),
                "rating": r.get("rating"),
                "user_ratings_total": r.get("user_ratings_total"),
                "types": r.get("types"),
                "website": None,  # could be filled via place details if needed
                "phone": None,
                "source": "google_places",
            })

        return normalized


if __name__ == "__main__":
    tool = FetchGooglePlacesFallback(query="Black-owned restaurant Oakland")
    print(tool.run()[:3])

