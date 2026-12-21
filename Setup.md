# Setup and Execution Guide

## Requirements
- Python 3.10 or later
- pip
- A computer with sufficient memory to run the YOLO models
- A traffic video in MP4 format

## Install Dependencies

Run:

```bash
pip install ultralytics easyocr opencv-python-headless pandas matplotlib numpy
```

## Model Files

Place the following trained model files in the project directory:

- `Vehicle_Detection_best.pt`
- `Number_Plate_best.pt`

These files are required to run the inference notebook.

## Run Using Google Colab

1. Open `Vipplav_Traffic_Vision_Pipeline.ipynb` in Google Colab.
2. Run the dependency installation cell.
3. Upload `Vehicle_Detection_best.pt` and `Number_Plate_best.pt` when prompted.
4. Run the model loading cell.
5. Upload your traffic video when prompted.
6. Execute the remaining cells.
7. Download the generated `results.csv`.

## Output Format

The generated CSV contains:

- `vehicle_class`
- `plate_text`
- `first_seen_seconds`

Each row represents a tracked vehicle. The plate text is left blank when it cannot be read.

## Notes
- No Roboflow API key is required for inference.
- Use the trained model weights supplied with the project.
- Processing time depends on video duration and available hardware.
- Number plate text extraction may be incomplete for small, blurry, or angled plates.