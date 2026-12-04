# Lesson 03 - GPU Setup and Cloud

Status: Completed
Date: 2026-12-04

## Local Environment

- OS: RHEL 10.2
- CPU: Intel Core i7-10510U
- PyTorch: 2.15.0+cpu
- CUDA: Unavailable
- PyTorch CPU threads: 4

## Cloud Environment

- Provider: Google Colab
- GPU: NVIDIA Tesla T4
- NVIDIA driver: 580.82.07
- CUDA: 13.0
- PyTorch: 2.14.1+cu130
- PyTorch-reported VRAM: 15.64 GB / 14.56 GiB

## Benchmark

Matrix dimensions: 5000 x 5000
Method: Warm-up followed by median of three runs.

| Device | Execution Time |
|---|---:|
| Local Intel CPU | 6.2647 s |
| Google Colab CPU | 2.3141 s |
| NVIDIA Tesla T4 | 0.0682 s |

Colab GPU speedup: 33.92x

## GPU Memory Planning

Illustrative runtime reserve: 25%
Model weight budget: approximately 11.73 GB

| Precision | Theoretical Parameter Capacity |
|---|---:|
| FP32 | 2.93B |
| FP16 | 5.86B |
| INT8 | 11.73B |
| INT4 | 23.46B |

These are theoretical weight-memory estimates.
Actual inference capacity depends on model architecture,
KV cache, context length, concurrency and runtime overhead.

## Engineering Decisions

- Retain CPU-only PyTorch on the local workstation.
- Use cloud GPUs for accelerator-dependent experiments.
- Avoid unnecessary local CUDA installations.
- Benchmark workloads before selecting hardware.
- Account for runtime memory overhead when sizing models.
