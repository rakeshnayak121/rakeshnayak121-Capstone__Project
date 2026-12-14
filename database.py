
import sqlite3


class CountryDatabaseManager:

    def __init__(self, db_name="countries.db"):

        self.db_name = db_name
        self.create_table()

    def get_connection(self):

        return sqlite3.connect(self.db_name)

    def create_table(self):

        with self.get_connection() as conn:

            cursor = conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS countries (
                    country_name TEXT PRIMARY KEY,
                    capital TEXT NOT NULL,
                    population INTEGER NOT NULL,
                    area REAL NOT NULL
                )
            """)

    # CREATE
    def create_country(self, country):

        with self.get_connection() as conn:

            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO countries
                (country_name, capital, population, area)
                VALUES (?, ?, ?, ?)
            """, (
                country["country_name"],
                country["capital"],
                country["population"],
                country["area"]
            ))

            return cursor.rowcount > 0

    # READ ALL
    def get_all_countries(self):

        with self.get_connection() as conn:

            conn.row_factory = sqlite3.Row

            cursor = conn.cursor()

            cursor.execute("SELECT * FROM countries")

            return [
                dict(row) for row in cursor.fetchall()
            ]

    # READ ONE
    def get_country(self, country_name):

        with self.get_connection() as conn:

            conn.row_factory = sqlite3.Row

            cursor = conn.cursor()

            cursor.execute(
                "SELECT * FROM countries WHERE country_name = ?",
                (country_name,)
            )

            row = cursor.fetchone()

            return dict(row) if row else None

    # UPDATE
    def update_country(self, country_name, country):

        with self.get_connection() as conn:

            cursor = conn.cursor()

            cursor.execute("""
                UPDATE countries
                SET capital = ?,
                    population = ?,
                    area = ?
                WHERE country_name = ?
            """, (
                country["capital"],
                country["population"],
                country["area"],
                country_name
            ))

            return cursor.rowcount > 0

    # DELETE
    def delete_country(self, country_name):

        with self.get_connection() as conn:

            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM countries WHERE country_name = ?",
                (country_name,)
            )

            return cursor.rowcount > 0

    # INSERT SCRAPED DATA
    def seed_countries(self, countries):

        with self.get_connection() as conn:

            cursor = conn.cursor()

            cursor.executemany("""
                INSERT INTO countries
                (country_name, capital, population, area)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(country_name) DO UPDATE SET
                    capital = excluded.capital,
                    population = excluded.population,
                    area = excluded.area
            """, [
                (
                    c["country_name"],
                    c["capital"],
                    c["population"],
                    c["area"]
                )
                for c in countries
            ])

            return cursor.rowcount
