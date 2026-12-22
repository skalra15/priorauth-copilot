"""The Postgres schema must turn on row-level security for every table.

Supabase exposes public-schema tables through a REST API, and a table with
RLS off there can be read, edited, or deleted by anyone with the project's
public anon key. Supabase flagged this on the production project.
"""

from __future__ import annotations

from priorauth import db


def test_every_table_is_found():
    assert set(db.POSTGRES_TABLES) == {
        "policies",
        "policy_codes",
        "code_descriptions",
        "extracted_criteria",
        "llm_cache",
    }


def test_postgres_schema_enables_rls_on_every_table():
    for table in db.POSTGRES_TABLES:
        assert f"ALTER TABLE {table} ENABLE ROW LEVEL SECURITY;" in db._SCHEMA_POSTGRES


def test_sqlite_schema_has_no_rls_statements():
    # SQLite has no row-level security and would reject the statement.
    assert "ROW LEVEL SECURITY" not in db.SCHEMA
