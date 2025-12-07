CREATE SCHEMA IF NOT EXISTS content;

CREATE TABLE IF NOT EXISTS content.film_work (
    id uuid PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT,
    creation_date DATE,
    rating FLOAT,
    type TEXT NOT NULL,
    created TIMESTAMPTZ,
    modified TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS content.genre (
    id uuid PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    created TIMESTAMPTZ,
    modified TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS content.person (
    id uuid PRIMARY KEY,
    full_name TEXT NOT NULL,
    created TIMESTAMPTZ,
    modified TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS content.genre_film_work (
    id uuid PRIMARY KEY,
    genre_id uuid NOT NULL,
    film_work_id uuid NOT NULL,
    created TIMESTAMPTZ,
    CONSTRAINT genre_film_work_genre_fk
        FOREIGN KEY (genre_id) REFERENCES content.genre (id),
    CONSTRAINT genre_film_work_film_fk
        FOREIGN KEY (film_work_id) REFERENCES content.film_work (id)
);

CREATE TABLE IF NOT EXISTS content.person_film_work (
    id uuid PRIMARY KEY,
    person_id uuid NOT NULL,
    film_work_id uuid NOT NULL,
    role TEXT NOT NULL,
    created TIMESTAMPTZ,
    CONSTRAINT person_film_work_person_fk
        FOREIGN KEY (person_id) REFERENCES content.person (id),
    CONSTRAINT person_film_work_film_fk
        FOREIGN KEY (film_work_id) REFERENCES content.film_work (id)
);

CREATE INDEX IF NOT EXISTS film_work_rating_idx
    ON content.film_work (rating);

CREATE INDEX IF NOT EXISTS film_work_creation_date_idx
    ON content.film_work (creation_date);

CREATE INDEX IF NOT EXISTS film_work_creation_date_rating_idx
    ON content.film_work (creation_date, rating);

CREATE UNIQUE INDEX IF NOT EXISTS genre_film_work_film_genre_idx
    ON content.genre_film_work (film_work_id, genre_id);

CREATE UNIQUE INDEX IF NOT EXISTS person_film_work_film_person_role_idx
    ON content.person_film_work (film_work_id, person_id, role);
