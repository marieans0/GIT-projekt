import pandas as pd


def clean_gcps(all_gcps):
    """Convert GCP records to a DataFrame and standardize data types."""

    df_gcps = pd.DataFrame(all_gcps)

    # Count missing values before conversion
    missing_before = df_gcps.isna().sum()

    # Convert numeric columns
    numeric_columns = [
        "longitude",
        "latitude",
        "elevation",
        "pixel_x",
        "pixel_y",
        "X",
        "Y",
        "error_pixel"
    ]

    for column in numeric_columns:
        df_gcps[column] = pd.to_numeric(
            df_gcps[column],
            errors="coerce"
        )

    # Convert remaining data types
    df_gcps["error_class"] = df_gcps["error_class"].astype("string")
    df_gcps["enabled"] = df_gcps["enabled"].astype("boolean")

    # Check for new missing values after conversion
    missing_after = df_gcps.isna().sum()

    print("\nChange in missing values after conversion:")
    print(missing_after - missing_before)

    return df_gcps


def inspect_gcps(df_gcps):
    """Inspect the structure and quality of the GCP data."""

    print("\nFirst five rows:")
    print(df_gcps.head())

    print("\nDataFrame dimensions:")
    print(df_gcps.shape)

    print("\nData types:")
    print(df_gcps.dtypes)

    print("\nMissing values per column:")
    print(df_gcps.isna().sum())

    print("\nGCPs with missing values:")
    print(df_gcps[df_gcps.isna().any(axis=1)].to_string())

    print("\nEnabled values:")
    print(df_gcps["enabled"].value_counts(dropna=False))