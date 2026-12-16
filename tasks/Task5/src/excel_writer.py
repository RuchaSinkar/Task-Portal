
import pandas as pd
from pathlib import Path


def save_to_excel(records, output_path):

    if not records:
        print("No data found to export.")
        return

    # Convert extracted records into a DataFrame
    df = pd.DataFrame(records)

    # Create output directory if it doesn't exist
    Path(output_path).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Save data into Excel
    df.to_excel(output_path, index=False)

    print(f"Excel file created successfully: {output_path}")
