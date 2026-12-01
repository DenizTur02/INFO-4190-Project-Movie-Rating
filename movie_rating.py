# Deniz Tur
# 100398619
# deniz.tur@student.kpu.ca

# INFO 4190 - Integration Project I (Fall 2026)
# Individual Project - Movie Rating System
# November 30, 2026


# Import
import csv

# Dataset
FILENAME = "06_ratings.csv"


def load_data(filename):
    """Read the movie ratings CSV file"""

    records = []

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            records.append(row)

    return records

def inspect_data(records):
    """Display basic info about the dataset"""

    print("===== Film Ratings Analysis =====")

    print(f"\nTotal records: {len(records)}")

    # Count unique movies
    movies = set(row["item"] for row in records)
    print(f"Unique movies: {len(movies)}")

    # Count unique users
    users = set(row["user_id"] for row in records)
    print(f"Unique users: {len(users)}")

    # Count unique categories
    categories = set(row["category"] for row in records)
    print(f"Movie categories: {len(categories)}")

    for category in sorted(categories):
        print(f" - {category}")

    print("\nFirst 5 records:")

    for row in records[:5]:
        print(row)


def main():

    # Load the dataset
    records = load_data(FILENAME)

    # Inspect the dataset
    inspect_data(records)


if __name__ == "__main__":
    main()

