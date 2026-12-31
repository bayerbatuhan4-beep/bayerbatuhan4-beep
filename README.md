<h1 align="center">AI & Machine Learning Portfolio</h1>
<p align="center">Python · Deep Learning · MLOps · Applied AI</p>
<p align="center">
  <a href="https://www.kaggle.com/batuhanbayer">Kaggle</a> &nbsp;·&nbsp;
  <a href="https://huggingface.co/btubayer">Hugging Face</a>
</p>

---

I am an AI student building practical machine learning experiments and learning how to make models reproducible, evaluate them honestly, and serve them reliably.

## Selected work

| Project | Focus | Status |
| --- | --- | --- |
| [Pneumonia classification](projects/pneumonia-cnn/pneumonia_cnn_kaggle.ipynb) | PyTorch CNNs, group-aware split, evaluation and error analysis | [Kaggle notebook](https://www.kaggle.com/code/batuhanbayer/pneumonia-classification-pytorch-cnn); original Colab metrics documented (not a new run) |
| [Breast cancer classification](projects/breast-cancer/breast_cancer_leakage_safe.ipynb) | 24 classifier / representation combinations, fold-safe preprocessing and held-out evaluation | [Kaggle notebook](https://www.kaggle.com/code/batuhanbayer/breast-cancer-leakage-safe-ml-benchmark); [24/24 candidates validated in CI](https://github.com/bayerbatuhan4-beep/bayerbatuhan4-beep/actions/runs/52855452522): 97.37% test accuracy, 97.13% macro F1 |
| [FIFA 23 player classification](projects/fifa23/fifa23_decision_tree.ipynb) | Gini/entropy decision trees, explicit feature allowlist, cross-validation | [Kaggle notebook](https://www.kaggle.com/code/batuhanbayer/fifa-23-decision-tree-rating-classification); execution outcome and dataset rights not independently verified |
| [Customer churn MLOps](projects/customer-churn-mlops) | DVC, training-only model selection, MLflow, synthetic drift | [Core pipeline and drift simulation passed CI](https://github.com/bayerbatuhan4-beep/bayerbatuhan4-beep/actions/runs/52857413354) |
| [Gemma 3 local chat](projects/gemma3-local-chat) | Ollama, Gradio, Docker, inference metrics | Two mocked-client unit tests passed; [public HF showcase](https://huggingface.co/spaces/btubayer/gemma3-local-chat) (static, no hosted inference) |
| [Great Britain STATS19 collision severity](projects/uk-traffic/uk_traffic_severity_benchmark.ipynb) | Imbalanced multiclass ML, PCA/LDA, macro F1 | [21/21 combinations passed on official 2025 DfT data](https://github.com/bayerbatuhan4-beep/bayerbatuhan4-beep/actions/runs/53048779727); Macro F1 0.364 vs majority 0.283 |

## Verification and responsible data use

- [Portfolio validation](https://github.com/bayerbatuhan4-beep/bayerbatuhan4-beep/actions/runs/52857413354): Python/notebook syntax, Gemma mocked tests, and synthetic churn pipeline passed.
- [Breast cancer benchmark](https://github.com/bayerbatuhan4-beep/bayerbatuhan4-beep/actions/runs/52855452522): fresh held-out results (97.37% accuracy, 97.13% macro F1, 99.70% ROC AUC); educational only, not clinical validation.
- [STATS19 collision severity](https://github.com/bayerbatuhan4-beep/bayerbatuhan4-beep/actions/runs/53048779727): 101,525 eligible official collision records, stratified sample of 10,000, 12 features, 21 candidates validated; selected Random Forest achieved macro F1 0.364 and balanced accuracy 0.365 (accuracy 0.644), compared with majority baseline macro F1 0.283 and accuracy 0.738. This is a retrospective educational benchmark; performance is limited and does not support operational decisions.
- Raw datasets and model weights are not bundled. Data-source credits and limitations are included in the project notebooks. The FIFA dataset rights remain unverified; no raw game assets are redistributed. The UK Traffic refactor uses the official final 2025 STATS19 collision CSV instead of the unverified coursework CSV. Raw records are not bundled.
- Do not commit credentials, personal information, raw patient records or private training data. See project-specific limitations before running or sharing results.

## Technical toolkit

**Machine learning:** Python, NumPy, pandas, scikit-learn, PyTorch  
**Applied AI:** Hugging Face Transformers, model inference, CNNs  
**Engineering:** Git, Docker, Flask, Streamlit, DVC, MLflow  
**Web:** HTML, CSS, JavaScript

## What I care about

- Reproducible experiments and meaningful evaluation metrics
- Clear documentation and honest limitations
- Keeping credentials outside source code
- Learning the full path from data preparation to model serving

Currently preparing selected projects for an AI, software development or IT internship.
