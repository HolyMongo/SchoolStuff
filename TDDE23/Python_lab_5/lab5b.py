

# Importera nödvändiga bibliotek, inklusive lösningar från förra omgången
import random
import cv2
from lab5a import *
import numpy

# ------------------------------------------
#  Helper functions
# ------------------------------------------


def multiply_tuple(tpl, mult):
    """Return a tuple where all elements are scaled by factor 'mult'.

    (a,b,c) * k = (a*k, b*k, c*k)
    """
    return tuple(map(lambda x: x*mult, tpl))


def add_tuples(tpl1, tpl2):
    """
    Return a the element-wise sum of tpl1 and tpl2.

    (a,b,c) + (d,e,f) = (a+d, b+e, c+f)
    """
    return tuple(map(lambda t1, t2: t1+t2, tpl1, tpl2))


# -------------------------------------------
#  Converting between python list and images
# -------------------------------------------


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


def greyscale_list_to_cvimg(lst, height, width):
    """Return a width x height grayscale OpenCV image with specified pixels."""
    img = numpy.zeros((height, width), numpy.uint8)

    for x in range(0, width):
        for y in range(0, height):
            img[y, x] = lst[y * width + x]

    return img








def pixel_constraint(hlow, hhigh, slow, shigh, vlow, vhigh):
    def is_black(hrv_pixel):
        if hlow <= hrv_pixel[0] <= hhigh and slow <= hrv_pixel[1] <= shigh and vlow <= hrv_pixel[2] <= vhigh:
            return 1
        else:
            return 0
    return is_black



hsv_plane = cv2.cvtColor(cv2.imread("Python_lab_5/plane.jpg"), cv2.COLOR_BGR2HSV)
plane_list = cvimg_to_list(hsv_plane)

is_sky = pixel_constraint(100, 150, 50, 200, 100, 255)
sky_pixels = list(map(lambda x: x * 255, map(is_sky, plane_list)))

cv2.imshow('sky', greyscale_list_to_cvimg(sky_pixels, hsv_plane.shape[0], hsv_plane.shape[1]))
cv2.waitKey(0)













orig_img = cv2.imread("Python_lab_5/plane.jpg")
orig_list = cvimg_to_list(orig_img)

def generator_from_image(orig_list):
    def get_pixel(i):
        return orig_list[i]
    return get_pixel
generator = generator_from_image(orig_list)
print(generator)
new_list = [generator(i) for i in range(len(orig_list))]

cv2.imshow('original', orig_img)
cv2.imshow('new', rgblist_to_cvimg(new_list, orig_img.shape[0], orig_img.shape[1]))
cv2.waitKey(0)












# Läs in en bild
plane_img = cv2.imread("Python_lab_5/plane.jpg")

# Skapa ett filter som identifierar himlen
condition = pixel_constraint(100, 150, 50, 200, 100, 255)

# Omvandla originalbilden till en lista med HSV-färger
hsv_list = cvimg_to_list(cv2.cvtColor(plane_img, cv2.COLOR_BGR2HSV))
plane_img_list = cvimg_to_list(plane_img)

# Skapa en generator som gör en stjärnhimmel
def generator1(index):
    val = random.random() * 255 if random.random() > 0.99 else 0
    return (val, val, val)

# Skapa en generator för den inlästa bilden
generator2 = generator_from_image(plane_img_list)

# Kombinera de två bilderna till en, alltså använd himmelsfiltret som mask
def combine_images(hsv_list, condition, generator1, generator2):
    return [generator1(i) if condition(hsv_list[i]) else generator2(i) for i in range(len(hsv_list))]
result = combine_images(hsv_list, condition, generator1, generator2)

# Omvandla resultatet till en riktig bild och visa upp den
new_img = rgblist_to_cvimg(result, plane_img.shape[0], plane_img.shape[1])
cv2.imshow('Final image', new_img)
cv2.waitKey(0)


img1 = cv2.imread("Python_lab_5/plane.jpg")
img2 = cv2.imread("Python_lab_5/flowers.jpg")
gradientMask = cv2.imread("Python_lab_5/gradient.jpg")

img1_list = cvimg_to_list(img1)
img2_list = cvimg_to_list(img2)
gradientMask_list = cvimg_to_list(gradientMask)

generator3 = generator_from_image(img1_list)
generator4 = generator_from_image(img2_list)
generator5 = generator_from_image(gradientMask_list)

def combine_images_smooth(generator1, generator2, gradienceGenerator):
    # return [add_tuples(multiply_tuple((generator1(pixelindex), (1 - gradience(gradienceGenerator(pixelindex))))), multiply_tuple(generator2(pixelindex), gradience(gradienceGenerator(pixelindex)))) for pixelindex in range(len(gradientMask_list))]
    # return [
    #     add_tuples(
    #         multiply_tuple(generator1(pixelindex), 1 - gradience(gradienceGenerator(pixelindex))),
    #         multiply_tuple(generator2(pixelindex), gradience(gradienceGenerator(pixelindex)))
    #     )
    #     for pixelindex in range(len(gradientMask_list))
    # ]
     return [
        add_tuples(
            multiply_tuple(generator1(i), 1 - (g := gradience(gradienceGenerator(i)))),
            multiply_tuple(generator2(i), g)
        )
        for i in range(len(gradientMask_list))
    ]


def gradience(rgb):
    r, g, b = rgb
    return (int(r) + int(g) + int(b))/(765)

print(gradience((255, 255, 255)))
print(gradience((128, 128, 128)))
print(gradience((0, 0, 0)))

result = combine_images_smooth(generator3, generator4, generator5)
blended_img = rgblist_to_cvimg(result, plane_img.shape[0], plane_img.shape[1])
cv2.imshow('Blended image', blended_img)
cv2.waitKey(0)