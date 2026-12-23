# Measurements and attribution

Murat Köklü and İlker Ali Özkan, [Dry Bean](https://doi.org/10.24432/C50S4B), UCI Machine Learning Repository, 2020, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Related article [Multiclass Classification of Dry Beans Using Computer Vision and Machine Learning Techniques](https://doi.org/10.1016/j.compag.2020.105507). No endorsement is implied.

The dataset describes extracted image features. There are no original photographs in this project. Each ARFF row has 16 numeric features and a cultivar. GrainLens removed 68 duplicate feature vectors, retained six inputs and transformed them into two alternative feature families. IDs are one-based original row numbers. The browser includes the held-out subset, predictions are recomputed for each experiment.

Use the exact header in [example.csv](../web/example.csv). Use plain decimal numbers, a period as decimal separator and one specimen per line. Up to 2,000 rows and 500,000 bytes. IDs must start with an ASCII letter or digit and contain only ASCII letters, digits, underscores or hyphens, up to 40 characters.

| Column | Meaning | Unit |
|---|---|---|
| id | Opaque row identifier | unique text |
| area | Segmented area | pixels squared |
| perimeter | Outline length | pixels |
| major | Fitted major axis | pixels |
| minor | Fitted minor axis | pixels |
| convex | Convex hull area | pixels squared |
| extent | Segmented area divided by bounding-box area | fraction |

The shape descriptors are axis ratio, solidity, circularity, equivalent diameter divided by major axis, ellipse fill and extent. The size-aware network adds logs of the first five numeric fields. A factor s multiplies lengths by s and areas by s². Ratios remain invariant by construction. Actual resampling, lighting, segmentation and orientation can change them.
