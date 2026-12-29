"""Build-only conversion of the saved forest for single-profile inference."""
import joblib
import numpy as np
from ml.small_forest import SmallForest
from ml.survey import positive_probabilities


def main():
    bundle = joblib.load("ml/models/survey-recommender.joblib")
    forest = bundle["preferences"]
    small = SmallForest(forest)
    rng = np.random.default_rng(42)
    x = rng.integers(0, 2, size=(128, forest.n_features_in_)).astype(float)
    np.testing.assert_allclose(positive_probabilities(forest, x),
                               positive_probabilities(small, x), atol=1e-12, rtol=0)
    bundle["preferences"] = small
    joblib.dump(bundle, "compact.joblib", compress=3)


if __name__ == "__main__":
    main()
