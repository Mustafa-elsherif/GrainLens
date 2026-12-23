# Evaluation and limitations

The ARFF has 13,611 rows. After exact deduplication the 13,543 retained rows also have unique six-field inputs. Stratified splits reserve 8,667 for fitting, 2,167 for calibration and 2,709 for testing. The source provides no grower groups or acquisition batches for this experiment. Similar samples may cross partitions. The result is an in-dataset check, not field validation.

The two networks use training-fold standardization, hidden widths 48 and 24, ReLU activations, Adam and early stopping on an internal split of the fit pool. Final selection stopped after 45 epochs with size features and 30 without. The calibration pool is separate. See the [size](size-learning.json) and [shape](shape-learning.json) logs.

## Classification and set coverage

For each class, sort calibration nonconformity scores 1 − p(true class). Choose rank ceil((n + 1) × 0.9), using a permissive threshold if it exceeds n. Include a candidate when its score is at or below this cutoff. The nominal 90% target assumes exchangeability. It does not guarantee a particular test result, correctness on one sample or coverage under a camera shift.

The measured coverage was 89.70% with size and 89.74% without it. The size model returned 127 empty sets and three multi-class sets. The shape model returned four empty sets and 1,107 multi-class sets. Empty means no candidate passed. A first-choice label is still displayed to show how the network scored the sample.

## Manual review

Flag a row if top choices disagree, or if the size-aware set differs from its singleton first choice. Of 2,709 test rows, 612 were flagged. There were 191 size-model errors and **64 escaped the rule**. The two models can agree and both be wrong. See [counts per class](review.json).

The size model alone was correct on 443 specimens and the shape model alone on 64. Resampling paired test rows 3,000 times gives a 95% percentile interval of 12.44–15.47 percentage points for the size model's advantage at original scale. The [interval](paired.json) does not include training or acquisition variation.

## Magnification stress test

At 120% scale the size model fell to 49.80% accuracy, with approximately 43% set coverage. Shape-only accuracy remained 78.96% because all six inputs are ratios. This algebraic intervention does not simulate a physical camera. Inspect the [seven settings, confusion matrices and log losses](../web/benchmark.json).
