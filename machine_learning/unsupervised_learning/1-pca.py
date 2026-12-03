#!/usr/bin/env python3
"""Dimensionality reduction with Principal Component Analysis."""
from sklearn import decomposition


def Apply_PCA(X, n_components, random_state):
    """Perform PCA on tabular data.

    Args:
        X (numpy.ndarray): data of shape (n_samples, n_features)
        n_components (int | float | None): number of components to keep
            (int), minimum fraction of variance to preserve (float between
            0 and 1), or all components (None)
        random_state (int): random seed for reproducibility

    Returns:
        numpy.ndarray: the data transformed into principal component space
        sklearn.decomposition.PCA: the fitted PCA instance
    """
    pca = decomposition.PCA(n_components=n_components,
                            random_state=random_state)
    X_pca = pca.fit_transform(X)
    return X_pca, pca
