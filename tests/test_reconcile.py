import pandas as pd
from Mitez import MitezReconciler

def test_simple_merge(tmp_path):
    # Create sample CSV files in temp directory
    file1 = tmp_path / "data1.csv"
    file2 = tmp_path / "data2.csv"

    df1 = pd.DataFrame({
        "name": ["Alice", "Bob"],
        "age": [25, 30],
        "gender": ["F", "M"]
    })

    df2 = pd.DataFrame({
        "name": ["Alice", "Charlie"],
        "age": [25, 35],
        "gender": ["F", "M"]
    })

    df1.to_csv(file1, index=False)
    df2.to_csv(file2, index=False)

    # Reconcile using your class
    reconciler = MitezReconciler([str(file1), str(file2)], similarity_threshold=0.9)
    merged, not_merged = reconciler.reconcile(key_column="name")

    # Check if all expected names are present
    names = merged["name"].tolist()
    assert "Alice" in names
    assert "Bob" in names
    assert "Charlie" in names

    # Check if confidence score is added
    assert "confidence_score" in merged.columns

    # Check that not_merged is a DataFrame (even if empty)
    assert isinstance(not_merged, pd.DataFrame)
