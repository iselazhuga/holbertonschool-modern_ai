# Unsupervised Learning

Feature standardization, dimensionality reduction with PCA, and clustering
with K-Means and Agglomerative clustering, using scikit-learn.

## Tasks

| File | Description |
| --- | --- |
| `0-standardize.py` | `Standardize(X)`: standardizes tabular data to zero mean and unit variance |
| `1-pca.py` | `Apply_PCA(X, n_components, random_state)`: PCA with a fixed number of components, a variance fraction, or all components |
| `2-k_means.py` | `K_Means(X, n_clusters, random_state)`: creates and fits a K-Means clustering model |
| `3-optimal_k.py` | `optimal_k(X, max_clusters, random_state)`: inertia (elbow method) and silhouette score for k = 2..max_clusters |
| `4-agglomerative.py` | `Agglomerative_Clustering(X, n_clusters, random_state, n_components, use_pca_data=True)`: Ward clustering, optionally on PCA-reduced data, with its silhouette score |
