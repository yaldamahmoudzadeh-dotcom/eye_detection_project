import cv2

# Load the eye detection model
eye_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_eye.xml'
)

# Read the eye image
image = cv2.imread('eye.jpg.webp')
print("NEW CODE IS RUNNING")
if image is None:
    print("Image not found!")
    exit()

# Convert image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Detect eyes
eyes = eye_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=5
)

# Draw rectangles around detected eyes
for (x, y, w, h) in eyes:
    cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)

# Show the result
print("Number of eyes detected:", len(eyes))

cv2.imshow("Eye Detection Result", image)
cv2.waitKey(0)
cv2.destroyAllWindows()