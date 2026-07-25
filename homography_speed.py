import cv2
import numpy as np

cap = cv2.VideoCapture('td-traynard-sideline.mp4')
cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
ret, frame = cap.read()

calib_points = []

def click_event(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        calib_points.append((x, y))
        print(f"Point {len(calib_points)}: ({x}, {y})")

cv2.namedWindow("Click 4 known field points IN ORDER")
cv2.setMouseCallback("Click 4 known field points IN ORDER", click_event)

print("Click 4 points: 30yd line, 40yd line, 50yd line (near sideline), then 40yd line (far sideline).")
print("Press 'q' when done clicking all 4.")

while True:
    cv2.imshow("Click 4 known field points IN ORDER", frame)
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q') or len(calib_points) >= 4:
        break

cv2.destroyAllWindows()
print("\nCalibration pixel points:", calib_points)

real_world_points = np.array([
    [30, 0],
    [40, 0],
    [50, 0],
    [40, 53.33]
], dtype=np.float32)

pixel_points = np.array(calib_points, dtype=np.float32)

H, status = cv2.findHomography(pixel_points, real_world_points)
print("\nHomography matrix computed.")

positions = []
with open('positions.txt', 'r') as f:
    for line in f:
        frame_num, x, y = map(int, line.strip().split(','))
        positions.append((frame_num, x, y))

fps = cap.get(cv2.CAP_PROP_FPS)

real_positions = []
for frame_num, x, y in positions:
    pt = np.array([[[x, y]]], dtype=np.float32)
    real_pt = cv2.perspectiveTransform(pt, H)
    rx, ry = real_pt[0][0]
    real_positions.append((frame_num, rx, ry))

print("\nSpeed readings:")
max_speed_mph = 0

for i in range(10, len(real_positions), 10):
    f1, x1, y1 = real_positions[i-10]
    f2, x2, y2 = real_positions[i]

    frame_diff = f2 - f1
    if frame_diff == 0:
        continue

    dist_yards = ((x2 - x1)**2 + (y2 - y1)**2) ** 0.5
    time_sec = frame_diff / fps
    yards_per_sec = dist_yards / time_sec
    mph = yards_per_sec * 3600 / 1760

    print(f"{f1}-{f2}: {mph:.1f} MPH")
    if mph > max_speed_mph and mph < 30:
        max_speed_mph = mph

print(f"\nTOP SPEED: {max_speed_mph:.2f} MPH")
