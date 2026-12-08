from src.fetch_data import fetch_collection, fetch_images, fetch_gcps
from src.clean_data import (
    clean_images,
    inspect_images,
    clean_gcps,
    inspect_gcps,
    inspect_relationship
)
from src.transform_data import transform_gcps

def main():
    """Run the data collection and cleaning workflow."""

    collection_id = 1

    # Retrieve collection information
    collection = fetch_collection(collection_id)

    print("Collection ID:", collection["id"])
    print("Name:", collection["name"])
    print("Number of images:", collection["nImages"])
    print("Georeferenced images:", collection["nGeoref"])

    # Retrieve images
    images = fetch_images(collection_id, limit=5)

    print("\nTotal matching images:", images["count"])
    print("Retrieved images:", len(images["rows"]))

    # Clean image data
    df_images = clean_images(images)

    # Inspect image data
    inspect_images(df_images)

    # Retrieve ground control points
    all_gcps = fetch_gcps(images, collection_id)

    print("\nTotal number of GCPs:", len(all_gcps))

    # Clean GCP data
    df_gcps = clean_gcps(all_gcps)

    # Inspect data quality
    inspect_gcps(df_gcps)

    # Inspect relationship between images and GCPs
    inspect_relationship(df_images, df_gcps)

    # Transform GCP coordinates
    df_gcps = transform_gcps(df_gcps)

    # Inspect transformed coordinates
    print("\nTransformed GCP coordinates:")
    print(df_gcps[[
        "image_id",
        "gcp_id",
        "X",
        "Y",
        "longitude_wgs84",
        "latitude_wgs84"
    ]])

    print("\nDataFrame dimensions after transformation:")
    print(df_gcps.shape)


if __name__ == "__main__":
    main()
