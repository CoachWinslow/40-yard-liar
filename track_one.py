import cv2

cap = cv2.VideoCapture('endzone-longrun.mp4')
ret, frame = cap.read()

# This opens a window - draw a box around T. Roberts, then press ENTER
bbox = cv2.selectROI("Select Player", frame, False)
cv2.destroyAllWindows()

tracker = cv2.legacy.TrackerCSRT_create()
tracker.init(frame, bbox)

fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
out = cv2.VideoWriter('single_player_output.mp4', cv2.VideoWriter_fourcc(*'mp4v'), fps, (width, height))

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    success, bbox = tracker.update(frame)
    if success:
        x, y, w, h = [int(v) for v in bbox]
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame, "T. Roberts", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    out.write(frame)

cap.release()
out.release()
print("Done. Output saved as single_player_output.mp4")
