# Evaluation and Complexity Analysis

## Classification metrics
Report accuracy, macro and weighted precision, recall and F1-score, confusion matrix, per-class metrics and support counts. Include confidence calibration or threshold analysis if implemented.

## Generalization protocol
Use a held-out test set. Prefer signer-independent splits to test generalization to unseen signers. Avoid splitting adjacent video frames from the same recording across train and test. Document class balance and data limitations.

## Runtime measurements
Measure:
- Landmark extraction latency.
- Classifier inference latency.
- End-to-end prediction latency.
- Throughput (predictions per second).
- Peak memory usage.
- Model artifact size.

Report hardware, software versions, input resolution, warm-up procedure, number of repetitions and summary statistic (for example median and p95). Do not invent results.

## Complexity discussion
Let N be the number of training samples, d the feature dimension, K the number of classes and T the number of frames in a sequence.
- Landmark extraction depends on frame resolution and the MediaPipe implementation; measure empirically.
- A linear SVM prediction is approximately O(d) per class decision, with implementation-dependent costs.
- A tree ensemble prediction is approximately O(number_of_trees × tree_depth).
- An MLP forward pass is approximately the sum of multiply-add operations across adjacent layer widths.
- A recurrent sequence model scales with sequence length T and its hidden/input dimensions; provide the actual architecture before calculating a concrete estimate.

## Reporting rules
Clearly separate theoretical estimates from measured runtime. State hardware and dataset limitations. Never report a benchmark that was not run.
