#!/usr/bin/env python3
"""Choosing the optimal number of clusters for K-Means."""
from sklearn import metrics
K_Means = __import__('2-k_means').K_Means


def optimal_k(X, max_clusters, random_state):
    """Evaluate K-Means clustering for k from 2 to max_clusters.

    Args:
        X (numpy.ndarray): data of shape (n_samples, n_features)
        max_clusters (int): maximum number of clusters to evaluate (>= 2)
        random_state (int): random seed for reproducibility

    Returns:
        list[int]: the evaluated cluster numbers
        list[float]: the inertia of each model, for the elbow method
        list[float]: the silhouette score of each model
    """
    ks = list(range(2, max_clusters + 1))
    inertia_values = []
    silhouette_values = []
    for k in ks:
        model = K_Means(X, n_clusters=k, random_state=random_state)
        inertia_values.append(float(model.inertia_))
        silhouette_values.append(
            float(metrics.silhouette_score(X, model.labels_)))
    return ks, inertia_values, silhouette_values
