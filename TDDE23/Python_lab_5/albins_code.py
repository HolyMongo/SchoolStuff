import math
import cv2
import numpy


def cvimg_to_list(img):
    pixel_list = []
    for i in range(len(img)):
        for j in range(len(img[i])):
            pixel = img[i][j]
            b = int(pixel[0])
            g = int(pixel[1])
            r = int(pixel[2])
            pixel_list.append((b, g, r))
    return pixel_list

def unsharp_mask(N):
    s = 4.5
    k = N//2
    indices = [i for i in range(-k, k+1)]
    kernel = [[-(1 / (2 * math.pi * s**2)) * math.exp(-(x**2 + y**2)/(2*s**2)) for x in indices] for y in indices]
    kernel[N//2][N//2] = 1.5
    return kernel
    
def rgblist_to_cvimg(lst, height, width):
    """Return a width x height OpenCV image with specified pixels."""
    # A 3d array that will contain the image data
    img = numpy.zeros((height, width, 3), numpy.uint8)

    for x in range(0, width):
        for y in range(0, height):
            pixel = lst[y * width + x]
            img[y, x, 0] = pixel[0]
            img[y, x, 1] = pixel[1]
            img[y, x, 2] = pixel[2]

    return img

img = cv2.imread('Python_lab_5/plane.jpg')
list_img = cvimg_to_list(img)
converted_img = rgblist_to_cvimg(list_img, img.shape[0], img.shape[1])    # Bildens dimensioner
cv2.imshow("converted", converted_img)
cv2.waitKey(0)

import cv2
import numpy
import random 

def pixel_constraint(hlow, hhigh, slow, shigh, vlow, vhigh):
    
    def check(pixel):
        h = pixel[0]
        s = pixel[1]
        v = pixel[2]
        if hlow <= h <= hhigh and slow <= s <= shigh and vlow <= v <= vhigh:
            return 1
        else:
            return 0
    return check
        
#5B2

def generator_from_image(image_list):
    def generator(index):
        return image_list[index]
    return generator 




#5B3
print("test")
cv2.waitKey()
plane_img = cv2.imread('Python_lab_5/plane.jpg')
condition = pixel_constraint(100, 150, 50, 200, 100, 255)
hsv_list = cvimg_to_list(cv2.cvtColor(plane_img, cv2.COLOR_BGR2HSV))
plane_img_list = cvimg_to_list(plane_img)

def generator1(index):
    val = random.random() * 255 if random.random() > 0.99 else 0
    return (val, val, val)

generator2 = generator_from_image(plane_img_list)

def combine_images(pixels, condition, generator1, generator2):
    new_pixels = []
    for i, pixel in enumerate(pixels):
        if condition(pixel):
            new_pixels.append(generator1(i))
        else:
            new_pixels.append(generator2(i))
    return new_pixels 

result = combine_images(hsv_list, condition, generator1, generator2)
new_img = rgblist_to_cvimg(result, plane_img.shape[0], plane_img.shape[1])

cv2.imshow('Final image', new_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

def gradient_condition(pixel):
    return pixel[0] / 255

def combine_images(pixels, condition_func, generator1, generator2):
    new_pixels = []
    for i, pixel in enumerate(pixels):
        condition_value = condition_func(pixel)
        pix1 = generator1(i)
        pix2 = generator2(i)
        blended = tuple([int(pix1[c] * condition_value + pix2[c] * (1 - condition_value)) for c in range(3)])
        new_pixels.append(blended)
    return new_pixels 

flower_img = cv2.imread("python_lab_5/flowers.jpg")
plane_img = cv2.imread("python_lab_5/plane.jpg")
gradient_img = cv2.imread("python_lab_5/gradient.jpg")

flower_list = cvimg_to_list(flower_img)
plane_list = cvimg_to_list(plane_img)
gradient_list = cvimg_to_list(gradient_img)

flower_gen = generator_from_image(flower_list)
plane_gen = generator_from_image(plane_list)
result = combine_images(gradient_list, gradient_condition, flower_gen, plane_gen)

new_img = rgblist_to_cvimg(result, flower_img.shape[0], flower_img.shape[1],)
cv2.imshow('Blended Image', new_img)
cv2.waitKey(0)
cv2.destroyAllWindows()