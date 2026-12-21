import pandas as pd
from pathlib import Path

evaluation_folder = Path(__file__).resolve().parent

models = {
    "Vehicle Detection": "vehicle_training_results.csv",
    "Number Plate Detection": "plate_training_results.csv"
}

metrics = [
    "metrics/precision(B)",
    "metrics/recall(B)",
    "metrics/mAP50(B)",
    "metrics/mAP50-95(B)"
]

for model_name, filename in models.items():

    file_path = evaluation_folder / filename

    if not file_path.exists():
        print(f"\nMissing file: {filename}")
        continue

    df = pd.read_csv(file_path)
    df.columns = df.columns.str.strip()

    missing = [metric for metric in metrics if metric not in df.columns]

    if missing:
        print(f"\nRequired metrics missing in {filename}: {missing}")
        continue

    # Read metrics from the final training epoch
    final_results = df.iloc[-1]

    print(f"\n{model_name}")
    print("-" * 35)

    for metric in metrics:
        print(f"{metric}: {final_results[metric]:.4f}")