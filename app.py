from flask import Flask, render_template, request
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, dendrogram
from sklearn.preprocessing import StandardScaler
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Read number of clusters from form
        try:
            n_clusters = int(request.form.get("clusters", 2))
        except ValueError:
            n_clusters = 2

        # Load and preprocess the dataset
        df = pd.read_csv("METABRIC_RNA_Mutation.csv", low_memory=False)
        df = df.select_dtypes(include=["number"]).dropna(axis=1)
        df_scaled = StandardScaler().fit_transform(df)

        # Perform hierarchical clustering
        linked = linkage(df_scaled, method='ward')

        # Plot and save dendrogram (smaller image)
        plt.figure(figsize=(10, 6))  # smaller size
        dendrogram(linked,
                   orientation='top',
                   distance_sort='descending',
                   show_leaf_counts=False,
                   no_labels=True)
        plt.title('Hierarchical Clustering Dendrogram')
        plt.ylabel('Distance')
        plt.tight_layout()

        # Save plot
        os.makedirs("static", exist_ok=True)
        plt.savefig("static/dendrogram.png", dpi=100)  # reduced dpi
        plt.close()

        return render_template("index.html", dendrogram_image="static/dendrogram.png", clusters=n_clusters)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
