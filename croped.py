import cv2
import matplotlib.pyplot as plt
image = cv2.imread("blox.png")
image_rbg = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
plt.imshow(image_rbg)
plt.title("RGB Image")
plt.show()
blackandwhite = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
plt.imshow(blackandwhite, cmap="gray")
plt.title("Grayscale Image")
plt.show()
cropped_image = image[400:800, 550:900]
cropped_rgb = cv2.cvtColor(cropped_image, cv2.COLOR_BGR2RGB)
plt.imshow(cropped_rgb)
plt.title("Cropped Region")
plt.show()

