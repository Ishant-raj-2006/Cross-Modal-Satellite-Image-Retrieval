import os
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

from feature_extractor import extract_features


def search_similar_images(query_image_path, dataset_folder):
    """
    Search similar satellite images using cosine similarity.
    """

    query_features = extract_features(query_image_path)

    image_paths = []
    similarities = []

    # Search in all dataset folders
    for folder in ["optical", "sar", "multispectral"]:

        current_folder = os.path.join(dataset_folder, folder)

        if not os.path.exists(current_folder):
            continue

        for image_name in os.listdir(current_folder):

            image_path = os.path.join(current_folder, image_name)

            try:
                image_features = extract_features(image_path)

                score = cosine_similarity(
                    [query_features],
                    [image_features]
                )[0][0]

                image_paths.append(image_path)
                similarities.append(score)

            except:
                continue

    # Sort by similarity
    results = sorted(
        zip(image_paths, similarities),
        key=lambda x: x[1],
        reverse=True
    )

    return results