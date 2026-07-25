import cv2

cap = cv2.VideoCapture('td-traynard-sideline.mp4')
fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

out = cv2.VideoWriter('final_output.mp4', cv2.VideoWriter_fourcc(*'mp4v'), fps, (width, height))

positions = {}
with open('positions.txt', 'r') as f:
    for line in f:
        frame_num, x, y = map(int, line.strip().split(','))
        positions[frame_num] = (x, y)

frame_num = 0
last_known = None

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    if frame_num in positions:
        last_known = positions[frame_num]

    if last_known:
        x, y = last_known
        box_size = 40
        cv2.rectangle(frame, (x - box_size, y - box_size), (x + box_size, y + box_size), (0, 255, 0), 3)
        cv2.putText(frame, "T. Roberts", (x - box_size, y - box_size - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    out.write(frame)
    frame_num += 1

cap.release()
out.release()
print("Done. Output saved as final_output.mp4")
