# Traffic Vision Pipeline

## Project Overview
This project is a computer vision-based traffic monitoring pipeline that detects and classifies vehicles and extracts number plate text from traffic videos.

## Features
- Detects cars, motorcycles, buses, and trucks.
- Tracks vehicles across video frames using ByteTrack.
- Detects vehicle number plates.
- Extracts number plate text using EasyOCR.
- Generates a CSV file containing one record per tracked vehicle.

## Technologies Used
- Python
- YOLOv8 (Ultralytics)
- OpenCV
- EasyOCR
- ByteTrack
- Pandas
- Google Colab

## Project Files
- `Vipplav_Traffic_Vision_Pipeline.ipynb` – Inference notebook.
- `Vehicle_Detection_best.pt` – Trained vehicle detection model.
- `Number_Plate_best.pt` – Trained number plate detection model.
- `results.csv` – Sample video processing output.
- `setup.md` – Installation and execution instructions.
- `tests/` – Unit tests.
- `evaluation/` – Model evaluation scripts and results.
- `report/` – Project report.

## Output
The pipeline generates `results.csv` with the following columns:

| Column | Description |
|---|---|
| vehicle_class | Detected vehicle category |
| plate_text | Extracted number plate text; blank if unreadable |
| first_seen_seconds | First time the vehicle was detected |

## Limitations
Number plate recognition may be affected by camera angle, image resolution, motion blur, and lighting conditions. Some plates may not produce readable text.

## Execution
Refer to [setup.md](setup.md) for installation and execution instructions.