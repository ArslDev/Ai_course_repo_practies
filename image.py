import matplotlib.pyplot as plt
import matplotlib.image as mpimg

img = mpimg.imread("images.jpg")   # your image path
plt.imshow(img)
plt.axis("off")   # hide axis numbers
plt.show()