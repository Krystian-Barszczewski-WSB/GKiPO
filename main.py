import cv2
import numpy as np

image = cv2.imread("img/lemons.jpg")

gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

new_w = image.shape[1] // 2
new_h = image.shape[0] // 2

resized_image = cv2.resize(gray_image, (new_w, new_h), interpolation=cv2.INTER_AREA)

resized_h, resized_w = resized_image.shape[:2]

rotation_matrix = cv2.getRotationMatrix2D((new_w//2, new_h//2), 90, 1)

abs_cos = abs(rotation_matrix[0, 0])
abs_sin = abs(rotation_matrix[0, 1])
out_width = int(resized_h * abs_sin + resized_w * abs_cos)
out_height = int(resized_h * abs_cos + resized_w * abs_sin)

rotation_matrix[0, 2] += out_width//2 - new_w//2
rotation_matrix[1, 2] += out_height//2 - new_h//2

rotated_image = cv2.warpAffine(resized_image, rotation_matrix, (new_h, new_w))

print("Kształt (wysokość, szerokość):", rotated_image.shape)
print(rotated_image)

cv2.imshow("Obraz wynikowy", rotated_image)
cv2.waitKey(0)
cv2.destroyAllWindows()