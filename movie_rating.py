# Deniz Tur
# 100398619
# deniz.tur@student.kpu.ca

# INFO 4190 - Integration Project I (Fall 2026)
# Individual Project - Movie Rating System
# November 30, 2026


# Import
import csv
import time
from datetime import datetime
from collections import Counter, defaultdict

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

def clean_data(records):
    """Validate records and remove any invalid entries"""

    cleaned_records = []
    seen_ids = set()

    # Track why records are removed
    cleaning_log = {
        "missing_required_values": 0,
        "invalid_ratings": 0,
        "duplicate_ids": 0,
        "invalid_timestamps": 0,
        "missing_categories": 0
    }

    for row in records:
        # Check for missing required values
        required_fields = ["user_id", "item", "rating", "timestamp", "category", "rating_id"]

        if any (not row.get(field, "").strip() for field in required_fields):
            cleaning_log["missing_required_values"] += 1
            continue

        # Validate rating
        try:
            rating = float(row["rating"])

            # Rating should be between 1 and 5
            if not rating.is_integer() or not (1 <= rating <= 5):
                cleaning_log["invalid_ratings"] += 1
                continue

            row["rating"] = int(rating)  # Store as integer

        except ValueError:
            cleaning_log["invalid_ratings"] += 1
            continue

        # Validate timestamp
        try:
            datetime.fromisoformat(row["timestamp"])

        except ValueError:
            cleaning_log["invalid_timestamps"] += 1
            continue

        # Check for duplicate rating IDs
        rating_id = row["rating_id"]

        if rating_id in seen_ids:
            cleaning_log["duplicate_ids"] += 1
            continue

        seen_ids.add(rating_id)

        # Check for missing category
        if not row["category"].strip():
            row["category"] = "Unknown"
            cleaning_log["missing_categories"] += 1

        # Keep valid record
        cleaned_records.append(row)

    # Calculate the number of removed records
    total_removed = (
        cleaning_log["missing_required_values"]
        + cleaning_log["invalid_ratings"]
        + cleaning_log["duplicate_ids"]
        + cleaning_log["invalid_timestamps"]
    )

    return cleaned_records, cleaning_log, total_removed


def map_ratings(records):
    """Convert movie ratings into key-value pairs for analysis"""

    mapped_data = []

    for row in records:
        movie = row["item"]
        rating = int(row["rating"])

        # Create a key-value pair (movie, rating)
        mapped_data.append((movie, rating))

    return mapped_data

def group_ratings(mapped_data):
    """Group ratings by movie and calculate average ratings"""

    grouped_data = defaultdict(list)

    for movie, rating in mapped_data:
        grouped_data[movie].append(rating)

    
    return grouped_data

def reduce_ratings(grouped_data):
    """Calculate the average rating for each movie."""

    average_ratings = {}

    for movie, ratings in grouped_data.items():
        average = sum(ratings) / len(ratings)
        average_ratings[movie] = average

    return average_ratings

def top_rated_movies(grouped_data):
    """Find the five most frequently rated movies."""

    movie_counts = {
        movie: len(ratings)
        for movie, ratings in grouped_data.items()
    }

    return sorted(
        movie_counts.items(),
        key=lambda x: x[1],
        reverse=True
    )[:5]

def highest_rated_movies(grouped_data):
    """Find movies with the highest average rating."""

    movie_averages = {}

    for movie, ratings in grouped_data.items():

        if len(ratings) >= 5:
            movie_averages[movie] = sum(ratings) / len(ratings)

    return sorted(
        movie_averages.items(),
        key=lambda x: x[1],
        reverse=True
    )

def compare_categories(records):
    """Calculate average ratings for each movie category."""

    category_ratings = defaultdict(list)

    for row in records:
        category = row["category"]
        rating = int(row["rating"])

        category_ratings[category].append(rating)

    category_averages = {}

    for category, ratings in category_ratings.items():
        category_averages[category] = sum(ratings) / len(ratings)

    return category_averages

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

    start_time = time.perf_counter()

    # Load the dataset
    records = load_data(FILENAME)

    print(f"Original records: {len(records)}")

    # Clean the dataset
    cleaned_records, cleaning_log, total_removed = clean_data(records)

    print("\n===== DATA CLEANING REPORT =====")

    print(f"Original records: {len(records)}")
    print(f"Total records removed: {total_removed}")
    print(f"Remaining valid records: {len(cleaned_records)}")

    # Map ratings
    mapped_data = map_ratings(cleaned_records)

    print("\n===== MAPPING STAGE =====")
    print(f"Total key-value pairs: {len(mapped_data)}")
    print("First 5 mapped pairs:")

    for pair in mapped_data[:5]:
        print(pair)


    # Group ratings
    grouped_data = group_ratings(mapped_data)

    print("\n===== GROUPING STAGE =====")

    for movie, ratings in sorted(grouped_data.items()):
        print(f"{movie}: {len(ratings)} ratings")

    print(f"Original records: {len(records)}")
    print(f"Missing required values: {cleaning_log['missing_required_values']}")
    print(f"Invalid ratings: {cleaning_log['invalid_ratings']}")
    print(f"Duplicate rating IDs: {cleaning_log['duplicate_ids']}")
    print(f"Invalid timestamps: {cleaning_log['invalid_timestamps']}")
    print(f"Missing categories filled: {cleaning_log['missing_categories']}")

    print(f"Total records removed: {total_removed}")
    print(f"Remaining valid records: {len(cleaned_records)}")

    # Reduce ratings
    average_ratings = reduce_ratings(grouped_data)

    print("\n===== REDUCING STAGE =====")

    for movie, average in sorted(average_ratings.items()):
        print(f"{movie}: Average rating = {average:.2f}")

    # Step 6: Find the five most frequently rated movies
    print("\n===== TOP 5 MOST-RATED MOVIES =====")

    top_movies = top_rated_movies(grouped_data)

    for movie, count in top_movies:
        print(f"{movie}: {count} ratings")

    # Step 7: Find highest-rated movies
    print("\n===== HIGHEST-RATED MOVIES =====")

    highest_movies = highest_rated_movies(grouped_data)

    for movie, average in highest_movies:
        print(f"{movie}: {average:.2f}")

    # Step 8: Compare movie categories
    print("\n===== CATEGORY RATING COMPARISON =====")

    category_averages = compare_categories(cleaned_records)

    for category, average in sorted(category_averages.items()):
        print(f"{category}: {average:.2f}")


    # Inspect the dataset
    print("\n===== CLEANED DATASET INSPECTION =====")
    inspect_data(cleaned_records)

    end_time = time.perf_counter()
    print("\n===== PERFORMANCE MEASUREMENT =====")
    print(f"Total execution time: {end_time - start_time:.6f} seconds")


if __name__ == "__main__":
    main()

