"""FoodGorilla backend — API entry point (Application/Logic Layer).

Each team member registers their feature router here from their own
feature branch, keeping merge conflicts to a minimum:

    Member 1  app/routers/profile.py        (Story 1, 7)
    Member 2  app/routers/menu.py           (Story 2, 9)
    Member 3  app/routers/meal_builder.py   (Story 3, 10)
    Member 4  app/routers/dashboard.py      (Story 4, 11)
    Member 5  app/routers/vendor.py         (Story 5, 8)
    Member 6  app/routers/subscriptions.py  (Story 6)
"""

import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="FoodGorilla API",
    description="API-driven three-tier food ordering & macro tracking platform",
    version="0.1.0",
)

# Allow the frontend container (and local dev server) to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "http://localhost:5173").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"service": "FoodGorilla API", "status": "running"}


@app.get("/health")
def health():
    """Used by docker-compose healthchecks and the Jenkins test stage."""
    return {"status": "ok"}
