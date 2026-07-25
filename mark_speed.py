import cv2

cap = cv2.VideoCapture('td-traynard-sideline.mp4')
fps = cap.get(cv2.CAP_PROP_FPS)
positions = []
frame_num = 0

print(f"Video FPS: {fps}")
print("Click on T. Roberts each frame. Press 'n' to advance frame. Press 'q' to quit and save.")

ret, frame = cap.read()

def click_event(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        positions.append((frame_num, x, y))
        print(f"Frame {frame_num}: ({x}, {y})")

cv2.namedWindow("Mark Player")
cv2.setMouseCallback("Mark Player", click_event)

while ret:
    cv2.imshow("Mark Player", frame)
    key = cv2.waitKey(0) & 0xFF
    if key == ord('n'):
        ret, frame = cap.read()
        frame_num += 1
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

print("\nRecorded positions:")
for p in positions:
    print(p)

with open('positions.txt', 'w') as f:
    for p in positions:
        f.write(f"{p[0]},{p[1]},{p[2]}\n")

print(f"\nFPS was {fps} - saved to positions.txt")
