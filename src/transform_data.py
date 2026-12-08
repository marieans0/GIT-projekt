from pyproj import Transformer


def transform_gcps(df_gcps):
    """Transform GCP coordinates from EPSG:2056 to EPSG:4326."""

    # Define coordinate transformation
    transformer = Transformer.from_crs(
        "EPSG:2056",
        "EPSG:4326",
        always_xy=True
    )

    # Transform coordinates
    longitude, latitude = transformer.transform(
        df_gcps["X"].to_numpy(),
        df_gcps["Y"].to_numpy()
    )

    # Store transformed coordinates in new columns
    df_gcps["longitude_wgs84"] = longitude
    df_gcps["latitude_wgs84"] = latitude

    return df_gcps