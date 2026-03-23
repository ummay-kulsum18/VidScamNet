# **Beyond Metadata: Multimodal, Policy-Aware Detection of YouTube Scam Videos**
### **Abstract**
YouTube is a major platform for information and entertainment, but its wide accessibility also makes it attractive for scammers to upload deceptive or malicious content. Prior detection approaches rely largely on textual or statistical metadata, such as titles, descriptions, view counts, or likes, which are effective in many cases but can be evaded through benignlooking text, manipulated statistics, or other obfuscation strategies (e.g., ‘Leetspeak’), while ignoring visual cues. In this study, we systematically investigate multimodal approaches for detecting YouTube scams. Our dataset consolidates established scam categories and augments them with full-length videos and policy-grounded reasoning annotations. Experiments show that a text-only model using titles and descriptions (fine-tuned BERT) achieves moderate performance (76.61% F1 score), improving slightly with audio transcripts (77.98% F1 score). Visual analysis with a fine-tuned LLaVA-Video model performs better (79.61% F1 score), while a multimodal framework combining titles, descriptions, and video frames achieves the highest performance (82.96% F1 score). Moreover, the multimodal framework showed greater robustness to adversarial perturbations, with accuracy dropping only 1–3%, compared to 12–38% for modality-specific models. Beyond accuracy, the multimodal framework provides interpretable, policy-grounded reasoning, enhancing transparency and practical utility in automated moderation. Using this approach, we analyzed 6,374 in-the-wild YouTube videos and detected 1,864 scams with explicit reasoning, providing a valuable resource for future research.

## **Installation**

#### 1. Clone this repository
```bash
git clone https://github.com/ummay-kulsum18/VidScamNet
cd VidScamNet
```

#### 2. Set up the environment and install dependencies
```bash
conda create -n llava python=3.10 -y
conda activate llava
pip install --upgrade pip  # Enable PEP 660 support.
pip install -e ".[train]"
pip install -e .
```

## **Training**
#### To train the model on the entire dataset, submit the provided SLURM script:

```bash
sbatch scripts/train.sh
```

## **Inference**

#### 1. Generate predictions for each video

```bash
sbatch scripts/eval.sh
```

## **Demo**
#### To run inference on a single video, execute:

```python
python demo.py
```

## **Acknowledgement**
This codebase is built upon the original implementation of [LLaVA](https://github.com/LLaVA-VL/LLaVA-NeXT). We thank the authors for making their code publicly available. Please refer to the original repository for additional details and licensing information.
