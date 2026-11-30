
from pathlib import Path
import getpass
import psycopg

# Project paths
PROJECT_FOLDER = Path(__file__).resolve().parents[1]
CSV_FILE = (
    PROJECT_FOLDER
    / "data"
    / "processed"
    / "olist_order_reviews_dataset.csv"
)

EXPECTED_ROWS = 99_224

print("=" * 55)
print("OLIST REVIEW DATA IMPORT")
print("=" * 55)

if not CSV_FILE.exists():
    raise FileNotFoundError(f"CSV file not found: {CSV_FILE}")

# Ask for the PostgreSQL password securely
password = getpass.getpass("Enter PostgreSQL password: ")

try:
    with psycopg.connect(
        host="localhost",
        port=5432,
        dbname="olist_ecommerce",
        user="postgres",
        password=password
    ) as connection:

        with connection.cursor() as cursor:

            # Safety check: don't accidentally duplicate records
            cursor.execute(
                "SELECT COUNT(*) FROM public.order_reviews"
            )
            existing_rows = cursor.fetchone()[0]

            if existing_rows != 0:
                raise RuntimeError(
                    f"Table is not empty: {existing_rows} rows. "
                    "Import cancelled."
                )

            print("\nConnected to PostgreSQL.")
            print("Starting CSV import...")

            copy_sql = """
                COPY public.order_reviews (
                    review_id,
                    order_id,
                    review_score,
                    review_comment_title,
                    review_comment_message,
                    review_creation_date,
                    review_answer_timestamp
                )
                FROM STDIN
                WITH (
                    FORMAT CSV,
                    HEADER TRUE,
                    ENCODING 'UTF8'
                )
            """

            # Stream the CSV into PostgreSQL
            with cursor.copy(copy_sql) as copy:
                with open(CSV_FILE, "rb") as csv_file:
                    while True:
                        chunk = csv_file.read(1024 * 1024)

                        if not chunk:
                            break

                        copy.write(chunk)

            # Verify before committing
            cursor.execute(
                "SELECT COUNT(*) FROM public.order_reviews"
            )
            imported_rows = cursor.fetchone()[0]

            if imported_rows != EXPECTED_ROWS:
                raise RuntimeError(
                    f"Expected {EXPECTED_ROWS:,} rows, "
                    f"but found {imported_rows:,}. "
                    "Transaction will be rolled back."
                )

        # The connection context commits if everything succeeds

    print("\n" + "=" * 55)
    print("IMPORT SUCCESSFUL")
    print("=" * 55)
    print(f"Expected rows: {EXPECTED_ROWS:,}")
    print(f"Imported rows: {imported_rows:,}")
    print("Transaction committed successfully.")

except Exception as error:
    print("\nIMPORT FAILED")
    print("Error:", error)
    print("Any uncommitted changes have been rolled back.")
    raise
