import pandas as pd
import os

# File location
FILE_PATH = "data/weather.csv"

def load_to_csv(record):

    # Create the data folder if it does not exist
    os.makedirs("data", exist_ok=True)

    # Convert record to DataFrame
    df = pd.DataFrame([record])

    # Check if file already exists
    if os.path.exists(FILE_PATH):

        # Append data without writing header again
        df.to_csv(
            FILE_PATH,
            mode="a",
            header=False,
            index=False
        )

    else:

        # Create new CSV file with header
        df.to_csv(
            FILE_PATH,
            index=False
        )

    print("CSV updated successfully")
    print("Saved at:", os.path.abspath(FILE_PATH))

