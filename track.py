from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort
import cv2

model = YOLO('yolov8n.pt')
tracker = DeepSort(max_age=30)

cap = cv2.VideoCapture('endzone-longrun.mp4')
fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

out = cv2.VideoWriter('tracked_output.mp4', cv2.VideoWriter_fourcc(*'mp4v'), fps, (width, height))

while cap.isOpened():
	ret, frame = cap.read()
	if not ret: 
		break

	results = model(frame, classes=[0], verbose=False)[0]
	detections = []
	for box in results.boxes:
		x1, y1, x2, y2 = box.xyxy[0].tolist()
		conf = box.conf[0].item()
		detections.append(([x1, y1, x2 - x1, y2 - y1], conf, 'person'))

	tracks = tracker.update_tracks(detections, frame=frame)

	for track in tracks: 
		if not track.is_confirmed():
			continue
		track_id = track.track_id
		l, t, r, b = track.to_ltrb()
		cv2.rectangle(frame, (int(1), int(t)), (int(r), int(b)), (0, 255, 0), 2)
		cv2.putText(frame, f'ID {track_id}', (int(1), int(t) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

	out.write(frame)

cap.release()
out.release()
print("Done. Output saved as tracked_output.mp4")
