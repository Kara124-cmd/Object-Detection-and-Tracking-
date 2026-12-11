


# Part B - open the webcam and show frames
cap = cv2.VideoCapture(0)
while True:
    success, frame = cap.read()
    if not success:
        break
    cv2.imshow("Webcam - press q to quit", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
cap.release()
cv2.destroyAllWindows()