from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Genre:
    id: str
    name: str
    description: Optional[str]


@dataclass
class Person:
    id: str
    full_name: str


@dataclass
class FilmWork:
    id: str
    title: str
    description: Optional[str] = None
    creation_date: Optional[str] = None
    certificate: Optional[str] = None
    file_path: Optional[str] = None
    rating: Optional[float] = None
    type: str = "movie"




@dataclass
class GenreFilmWork:
    id: str
    film_work_id: str
    genre_id: str


@dataclass
class PersonFilmWork:
    id: str
    film_work_id: str
    person_id: str
    role: str
