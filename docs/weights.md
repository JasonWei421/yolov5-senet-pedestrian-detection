# Weights

This repository does not commit model weight files because GitHub blocks files
larger than 100 MB.

Put the trained weights in:

```text
logs/best_epoch_weights.pth
```

The current inference code loads that file by default. If you use a different
weight file, update `model_path` in `yolo.py`.
