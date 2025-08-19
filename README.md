# Gene Expression Clustering

This repository contains a **Gene Expression Clustering** project that applies unsupervised learning techniques to analyze gene expression data and uncover hidden biological patterns.

## Features
- Preprocessing of gene expression datasets
- Exploratory data analysis (EDA) and visualization
- Implementation of clustering techniques:
  - K-Means Clustering
  - Hierarchical Clustering
  - DBSCAN (if applicable)
- Dimensionality reduction for visualization (PCA, t-SNE)
- Evaluation of clustering performance using silhouette score and other metrics

## Tech Stack
- **Python**
- **Pandas, NumPy, Matplotlib, Seaborn**
- **Scikit-learn**
- **SciPy**

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/AbikshaaDevi/Gene_Expression_Clustering.git
   cd Gene_Expression_Clustering
   ```
2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Run the Jupyter notebooks for preprocessing, EDA, and clustering:
   ```bash
   jupyter notebook
   ```
2. Modify parameters in the notebooks (e.g., number of clusters) to experiment with different clustering approaches.

## Dataset
- The dataset includes gene expression values for multiple samples.  
- Data source: [Gene Expression Omnibus (GEO)](https://www.ncbi.nlm.nih.gov/geo/) or similar.

## Folder Structure
```
Gene_Expression_Clustering/
│-- data/               # Raw and processed datasets
│-- notebooks/          # Jupyter notebooks for clustering and analysis
│-- results/            # Clustering results and visualizations
│-- requirements.txt    # Dependencies
│-- README.md           # Project documentation
```

## Future Improvements
- Implement advanced clustering methods (Gaussian Mixture Models, Spectral Clustering)
- Apply deep learning-based dimensionality reduction (Autoencoders)
- Add interactive dashboards for visualization

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
