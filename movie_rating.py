# Deniz Tur
# 100398619
# deniz.tur@student.kpu.ca

# INFO 4190 - Integration Project I (Fall 2026)
# Individual Project - Movie Rating System
# November 30, 2026


# Import
import csv
from datetime import datetime
from collections import Counter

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

    print("=" * 45)
    print("       MOVIE RATINGS DATASET ANALYSIS")
    print("=" * 45)

    # Total number of records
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

    # Count ratings per category
    category_counts = Counter(row["category"] for row in records)
    print("\nRatings per category:")
    for category, count in sorted(category_counts.items()):
        print(f" - {category}: {count}")

    # Rating distribution
    ratings = [int(row["rating"]) for row in records]
    print("\nRating distribution:")
    print(f" - Minimum rating: {min(ratings)}")
    print(f" - Maximum rating: {max(ratings)}")

    # Timestamp range
    timestamps = [
        datetime.fromisoformat(row["timestamp"]) for row in records
    ]
    print("\nTimestamp range:")
    print(f" - Earliest timestamp: {min(timestamps)}")
    print(f" - Latest timestamp: {max(timestamps)}")

    # Check unique rating IDs
    rating_ids = [
        row["rating_id"] for row in records
    ]
    print("\nUnique rating IDs:")
    print(f" - Total unique rating IDs: {len(set(rating_ids))}")
    print(f" - Duplicate rating IDs: {len(rating_ids) - len(set(rating_ids))}")

    # Display sample records
    print("\nFirst 5 records:")
    for row in records[:5]:
        print(row)

    print("\n" + "=" * 45)
    print("         DATASET INSPECTION COMPLETE")
    print("=" * 45)


def main():

    # Load the dataset
    records = load_data(FILENAME)

    # Inspect the dataset
    inspect_data(records)


if __name__ == "__main__":
    main()

