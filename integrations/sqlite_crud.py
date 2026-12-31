"""Run parameterized SQLite CRUD in an isolated in-memory database.

Expected output:
employee: (1, 'Asha', 'Python Developer')
updated role: DevOps Engineer
remaining employees: 0
"""

import sqlite3


def run_demo() -> None:
    # The connection context commits a successful transaction or rolls it back.
    with sqlite3.connect(":memory:") as connection:
        connection.execute(
            "CREATE TABLE employees (id INTEGER PRIMARY KEY, name TEXT NOT NULL, role TEXT NOT NULL)"
        )
        connection.execute(
            "INSERT INTO employees (name, role) VALUES (?, ?)",
            ("Asha", "Python Developer"),
        )
        employee = connection.execute(
            "SELECT id, name, role FROM employees WHERE name = ?", ("Asha",)
        ).fetchone()
        print(f"employee: {employee}")

        connection.execute(
            "UPDATE employees SET role = ? WHERE id = ?", ("DevOps Engineer", employee[0])
        )
        updated_role = connection.execute(
            "SELECT role FROM employees WHERE id = ?", (employee[0],)
        ).fetchone()[0]
        print(f"updated role: {updated_role}")

        connection.execute("DELETE FROM employees WHERE id = ?", (employee[0],))
        remaining = connection.execute("SELECT COUNT(*) FROM employees").fetchone()[0]
        print(f"remaining employees: {remaining}")


if __name__ == "__main__":
    run_demo()
