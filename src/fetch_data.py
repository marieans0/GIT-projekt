import requests

BASE_URL = "https://smapshot.heig-vd.ch/api/v1"


# Helper function for API requests

def get_json(url, params=None):
    """Send a GET request and return the JSON response."""

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    return response.json()


# Collection

def fetch_collection(collection_id):
    """Retrieve information about an image collection."""

    url = f"{BASE_URL}/collections/{collection_id}"

    return get_json(url)


# Images from collection

def fetch_images(collection_id, limit=5, offset=0):
    """Retrieve images from a selected collection."""

    url = f"{BASE_URL}/images"

    params = {
        "collection_id": collection_id,
        "limit": limit,
        "offset": offset,
        "state[]": "validated"
    }

    return get_json(url, params=params)


# GCPs from images

def fetch_geoloc_data(images, collection_id):
    """Retrieve ground control points and camera poses for each image."""

    all_gcps = []
    all_poses = []

    for image in images["rows"]:
        image_id = image["id"]

        # Retrieve geolocation ID
        url = f"{BASE_URL}/images/{image_id}/geolocation_id"

        geolocation = get_json(url)
        geolocation_id = geolocation["geolocalisation_id"]

        # Retrieve geolocation data
        url = f"{BASE_URL}/geolocalisations/{geolocation_id}"

        geolocation_data = get_json(url)

        # Extract camera pose
        pose = geolocation_data.get("pose") or {}

        pose_record = {
            "image_id": image_id,
            "geolocation_id": geolocation_id,
            "camera_longitude": pose.get("longitude"),
            "camera_latitude": pose.get("latitude"),
            "camera_altitude": pose.get("altitude"),
            "camera_azimuth": pose.get("azimuth"),
            "camera_tilt": pose.get("tilt"),
            "camera_roll": pose.get("roll"),
            "camera_focal": pose.get("focal")
        }

        all_poses.append(pose_record)

        # Extract ground control points
        gcps = geolocation_data["gcp_json"]

        for gcp in gcps:
            gcp_record = {
                "collection_id": collection_id,
                "image_id": image_id,
                "geolocation_id": geolocation_id,
                "gcp_id": gcp["id"],
                "longitude": gcp.get("longitude"),
                "latitude": gcp.get("latitude"),
                "elevation": gcp.get("Z"),
                "pixel_x": gcp.get("x"),
                "pixel_y": gcp.get("y"),
                "X": gcp.get("X"),
                "Y": gcp.get("Y"),
                "error_pixel": gcp.get("ePix"),
                "error_class": gcp.get("eClass"),
                "enabled": gcp.get("enabled")
            }

            all_gcps.append(gcp_record)

    return all_gcps, all_poses