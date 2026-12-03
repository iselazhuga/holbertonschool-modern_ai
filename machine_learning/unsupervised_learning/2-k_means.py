#!/usr/bin/env python3
"""Clustering with K-Means."""
from sklearn import cluster


def K_Means(X, n_clusters, random_state):
    """Create and fit a K-Means clustering model.

    Args:
        X (numpy.ndarray): data of shape (n_samples, n_features)
        n_clusters (int): number of clusters to find
        random_state (int): random seed for reproducibility

    Returns:
        sklearn.cluster.KMeans: the K-Means instance fitted on X
    """
    return cluster.KMeans(n_clusters=n_clusters,
                          random_state=random_state).fit(X)
