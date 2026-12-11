
import cv2

# Part A - read and show an image
image = cv2.imread("test.jpg")
print(image.shape)
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imwrite("test_gray.jpg", gray)
cv2.imshow("Original Image", image)
cv2.imshow("Gray Image", gray)
cv2.waitKey(0)
cv2.destroyAllWindows()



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