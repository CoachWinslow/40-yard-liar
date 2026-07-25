from ultralytics import YOLO
model = YOLO('yolov8n.pt')
results = model('endzone-longrun.mp4', save=True)

