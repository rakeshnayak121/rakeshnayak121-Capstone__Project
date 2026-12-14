
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import sqlite3

from database import CountryDatabaseManager
from scraper import scrape_countries


app = FastAPI(
    title="Country Data API",
    description="REST API for country information",
    version="1.0"
)

db = CountryDatabaseManager()


class Country(BaseModel):

    country_name: str = Field(min_length=1)
    capital: str
    population: int = Field(ge=0)
    area: float = Field(ge=0)


class CountryUpdate(BaseModel):

    capital: str
    population: int = Field(ge=0)
    area: float = Field(ge=0)


@app.on_event("startup")
def initialize_database():

    countries = scrape_countries(limit=20)

    db.seed_countries(countries)


# GET ALL COUNTRIES
@app.get("/countries")
def get_countries():

    return db.get_all_countries()


# GET COUNTRY BY NAME
@app.get("/countries/{country_name}")
def get_country(country_name: str):

    country = db.get_country(country_name)

    if country is None:
        raise HTTPException(
            status_code=404,
            detail="Country not found"
        )

    return country


# CREATE COUNTRY
@app.post("/countries", status_code=201)
def create_country(country: Country):

    try:
        db.create_country(country.model_dump())

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Country already exists"
        )

    return {
        "message": "Country created successfully",
        "country": country.model_dump()
    }


# UPDATE COUNTRY
@app.put("/countries/{country_name}")
def update_country(
    country_name: str,
    country: CountryUpdate
):

    existing = db.get_country(country_name)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Country not found"
        )

    db.update_country(
        country_name,
        country.model_dump()
    )

    return {
        "message": "Country updated successfully"
    }


# DELETE COUNTRY
@app.delete("/countries/{country_name}")
def delete_country(country_name: str):

    deleted = db.delete_country(country_name)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Country not found"
        )

    return {
        "message": "Country deleted successfully"
    }
