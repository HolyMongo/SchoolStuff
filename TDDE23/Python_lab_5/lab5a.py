"""cvlib module, helper functions for image and tuple manipulation."""

import cv2
import numpy
import math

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











#----------------------------------------------------------------------------------------------------------------------
#uppgift 5a1
img2 = cv2.imread('Python_lab_5/PTP.jpg')
def cvimg_to_list(img2):
    bgrList = []
    for x in range(img2.shape[0]):
        for y in range(img2.shape[1]):
            bgrList.append(img2[x, y])

    return bgrList

cv2.imshow("picture", rgblist_to_cvimg(cvimg_to_list(img2), img2.shape[0], img2.shape[1]))
cv2.waitKey()


#5a2

def unsharp_mask(N):
    # kernel = []
    # # kernel = [unsharp_mask_function(X, Y) for X in range(-(N//2), N//2 + 1) for Y in range(-(N//2), N//2 + 1)]
    # kernel = [kernal[X] for X in range(-(N//2), N//2 + 1) for Y in range(-(N//2), N//2 + 1)]
    # return kernel
    kernel = [[unsharp_mask_function(X, Y) for X in range(-(N//2), N//2 + 1)] for Y in range(-(N//2), N//2 + 1)]
    return kernel

def unsharp_mask_function(X, Y):
    S = 4.5
    if X == 0 == Y:
        return 1.5
    else:
        return (-(1/(2*math.pi*(S**2))))*(math.e**(-1*(((X**2) + (Y**2))/(2*(S**2)))))

print(unsharp_mask(3))

# img3 = cv2.imread('image.jpg')
# kernel = numpy.array(unsharp_mask(11))
# filtered_img = cv2.filter2D(img3, -1, kernel)    
# cv2.imshow("filtered", filtered_img)
# cv2.waitKey(0)



#---------------------------------------------------------------------------------------------------------------
#5b

def pixel_constraint(hlow, hhigh, slow, shigh, vlow, vhigh):
    def is_black(pixel):
        if hlow <= pixel[0] <= hhigh and slow <= pixel[1] <= shigh and vlow <= pixel[2] <= vhigh:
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















