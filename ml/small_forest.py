import numpy as np


class SmallForest:
    """Keep split rules and positive leaf probabilities for binary outputs."""
    def __init__(self, forest):
        self.classes_ = forest.classes_
        assert all(list(c) == [0, 1] for c in self.classes_)
        self.trees = []
        for estimator in forest.estimators_:
            tree = estimator.tree_
            leaf = tree.children_left == -1
            left = tree.children_left.astype(np.int32)
            left[leaf] = -1 - np.arange(leaf.sum())
            self.trees.append((tree.feature.astype(np.int32), tree.threshold.copy(),
                               left, tree.children_right.astype(np.int32),
                               tree.value[leaf, :, 1].copy()))

    def predict_proba(self, matrix):
        rows = matrix.toarray() if hasattr(matrix, "toarray") else matrix
        rows = np.asarray(rows, dtype=np.float32)
        if not np.isfinite(rows).all():
            raise ValueError("Expected finite encoded features")
        result = np.zeros((len(rows), len(self.classes_)))
        for i, row in enumerate(rows):
            for feature, threshold, left, right, values in self.trees:
                node = 0
                while left[node] >= 0:
                    node = left[node] if row[feature[node]] <= threshold[node] else right[node]
                result[i] += values[-1 - left[node]]
        result /= len(self.trees)
        return [np.column_stack((1 - col, col)) for col in result.T]
