import pandas as pd
from difflib import SequenceMatcher


class MitezReconciler:
    def __init__(self, file_paths, similarity_threshold=0.95):
        """
        Initialize the reconciler with multiple file paths.

        Args:
            file_paths (list): List of CSV file paths.
            similarity_threshold (float): Threshold for matching similar records (0 to 1).
        """
        self.file_paths = file_paths
        self.similarity_threshold = similarity_threshold
        self.dataframes = [pd.read_csv(f) for f in file_paths]
        self.not_merged = []

    def _find_similar_column(self, col, ref_columns, threshold=0.8):
        """
        Find the most similar column name in reference columns.
        """
        best_match = col
        best_ratio = 0
        for ref_col in ref_columns:
            ratio = SequenceMatcher(None, col.lower(), ref_col.lower()).ratio()
            if ratio > best_ratio and ratio >= threshold:
                best_match = ref_col
                best_ratio = ratio
        return best_match

    def _align_columns(self):
        """
        Align all dataframes to use the same column names based on the first file.
        """
        ref_columns = self.dataframes[0].columns.tolist()
        aligned_dfs = [self.dataframes[0]]

        for df in self.dataframes[1:]:
            new_columns = {}
            for col in df.columns:
                new_columns[col] = self._find_similar_column(col, ref_columns)
            aligned_dfs.append(df.rename(columns=new_columns))

        self.dataframes = aligned_dfs

    def _calculate_similarity(self, val1, val2):
        """
        Calculate similarity ratio between two string values.
        """
        if pd.isna(val1) or pd.isna(val2):
            return 0
        return SequenceMatcher(None, str(val1).lower(), str(val2).lower()).ratio()

    def _rows_should_merge(self, row1, row2, key_column):
        """
        Determine if two rows should be merged based on key similarity.
        """
        val1 = row1.get(key_column)
        val2 = row2.get(key_column)

        if pd.isna(val1) or pd.isna(val2):
            return False

        if str(val1).lower() == str(val2).lower():
            return True

        similarity = self._calculate_similarity(val1, val2)
        return similarity >= self.similarity_threshold

    def _estimate_confidence(self, row):
        """
        Estimate a confidence score based on how complete the row is.
        """
        filled = row.notnull().sum()
        total = len(row)
        return f"{int((filled / total) * 100)}%"

    def reconcile(self, key_column=None):
        """
        Perform data reconciliation across the provided files.

        Args:
            key_column (str): The column to use as a key for matching (e.g. name or ID)

        Returns:
            merged (DataFrame): Final cleaned data
            not_merged (DataFrame): Similar but unmerged records
        """
        self._align_columns()

        if key_column is None:
            key_column = self.dataframes[0].columns[0]  # Use first column if none provided

        merged = self.dataframes[0].copy()

        for df in self.dataframes[1:]:
            for _, row in df.iterrows():
                match_found = False
                for idx, m_row in merged.iterrows():
                    if self._rows_should_merge(m_row, row, key_column):
                        for col in df.columns:
                            if pd.isna(m_row[col]) and not pd.isna(row[col]):
                                merged.at[idx, col] = row[col]
                        match_found = True
                        break
                if not match_found:
                    self.not_merged.append(row)
                    merged = pd.concat([merged, pd.DataFrame([row])], ignore_index=True)

        # Add confidence score
        merged["confidence_score"] = merged.apply(self._estimate_confidence, axis=1)

        # Convert not_merged to DataFrame
        not_merged_df = pd.DataFrame(self.not_merged) if self.not_merged else pd.DataFrame()

        return merged, not_merged_df
