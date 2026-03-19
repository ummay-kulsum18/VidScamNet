import os
import json
import glob
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import argparse


def calculate_metrics(data):
    labels = [item["label"] for item in data]
    predictions = [item["prediction"].lower().startswith("yes") for item in data]  # Convert to boolean
    #predictions = ["yes" in item["prediction"].lower() for item in data]

    accuracy = accuracy_score(labels, predictions)
    precision = precision_score(labels, predictions)
    recall = recall_score(labels, predictions)
    f1 = f1_score(labels, predictions)
    
    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1_score": f1
    }

def main():
    parser = argparse.ArgumentParser(description="Run Evaluation")
    parser.add_argument("--results_dir", type=str, default="results/VidScam")
    args = parser.parse_args()

    data = []
    for file in glob.glob(f"{args.results_dir}/outputs/*.json"):
        with open(file, "r") as f:
            x = json.load(f)
        if "label" not in x:
            continue
        data.append(x)
    print("Total sample:", len(data))
    metrics = calculate_metrics(data)
    print(metrics)


    with open(os.path.join(args.results_dir, "results.json"), "w") as f:
        json.dump(metrics, f, indent=4)


if __name__ == "__main__":
    main()