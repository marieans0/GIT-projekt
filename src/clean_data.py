import pandas as pd

def clean_images(images):
    """Convert image records to a DataFrame and standardize data types."""

    df_images = pd.DataFrame(images["rows"])

    df_images = df_images.rename(columns={"id": "image_id"})

    # Count missing values before conversion
    missing_before = df_images.isna().sum()

    # Convert text columns
    text_columns = [
        "original_id",
        "title",
        "state",
        "view_type"
    ]

    for column in text_columns:
        df_images[column] = df_images[column].astype("string")

    # Convert date columns
    date_columns = [
        "date_georef",
        "date_shot_min",
        "date_shot_max"
    ]

    for column in date_columns:
        df_images[column] = pd.to_datetime(
            df_images[column],
            errors="coerce"
        )

    # Convert boolean column
    df_images["is_published"] = df_images["is_published"].astype("boolean")

    # Check for new missing values after conversion
    missing_after = df_images.isna().sum()

    print("\nChange in missing image values after conversion:")
    print(missing_after - missing_before)

    # Extract image URL from media dictionary
    df_images["image_url"] = df_images["media"].apply(
        lambda media: media.get("image_url")
        if isinstance(media, dict)
        else None
    )

    df_images["image_url"] = df_images["image_url"].astype("string")

    # Remove original media column
    df_images = df_images.drop(columns=["media"])

    return df_images

def inspect_images(df_images):
    """Inspect image data and report data quality."""

    print("\nImage DataFrame:")
    print(df_images.head())

    print("\nImage DataFrame dimensions:")
    print(df_images.shape)

    print("\nImage data types:")
    print(df_images.dtypes)

    print("\nMissing values in image data:")
    print(df_images.isna().sum())

    print("\nExample image URLs:")
    print(
        df_images[["image_id", "image_url"]]
        .head()
        .to_string(index=False)
    )
    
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

    missing_gcps = df_gcps[df_gcps.isna().any(axis=1)]

    print("\nNumber of GCPs with missing values:")
    print(len(missing_gcps))

    print("\nExamples of GCPs with missing values:")
    print(missing_gcps.head().to_string())

    print("\nEnabled values:")
    print(df_gcps["enabled"].value_counts(dropna=False))


def inspect_relationship(df_images, df_gcps):
    """Inspect the relationship between images and GCPs."""

    print("\nAre image IDs unique?")
    print(df_images["image_id"].is_unique)

    print("\nDo all GCPs belong to a retrieved image?")
    print(df_gcps["image_id"].isin(df_images["image_id"]).all())

    print("\nNumber of GCPs per image:")
    print(df_gcps.groupby("image_id").size())

    print("\nAre GCP IDs unique within each geolocation?")
    print(
        not df_gcps.duplicated(
            subset=["geolocation_id", "gcp_id"]
        ).any()
    )


def clean_poses(all_poses):
    """Convert camera pose records to a DataFrame."""

    df_poses = pd.DataFrame(all_poses)

    numeric_columns = [
        "camera_longitude",
        "camera_latitude",
        "camera_altitude",
        "camera_azimuth",
        "camera_tilt",
        "camera_roll",
        "camera_focal"
    ]

    for column in numeric_columns:
        df_poses[column] = pd.to_numeric(
            df_poses[column],
            errors="coerce"
        )

    return df_poses