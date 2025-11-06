import cv2
import os
from PIL import Image
#"C:\Users\anniy\OneDrive\Documents\Jetlearn\openCV\opencv-assets-main\videocollage3.jpg"
# making image folder as the active directory
imagefolder = r"opencv-assets-main/CollagePics"
os.chdir(imagefolder)
mean_height = 0
mean_width = 0
num_of_images = len([i for i in os.listdir(imagefolder)])
# it counts how many images are in the directory and stores them in the variable 
# to read the images we need a for loop
for i in os.listdir(imagefolder):
    if i.lower().endswith((".jpg", ".jpeg", ".png")):
        im = Image.open(os.path.join(imagefolder, i))
# one by one we open the images
        w,h = im.size
# size return two things : width and height and stores them in these two variables
        mean_height += h
        mean_width += w
# adding mean width to width of image and mean height to height of the image
#converting the mean of images into integers
mean_width = int(mean_width/num_of_images)
mean_height = int(mean_height/num_of_images)
for i in os.listdir(imagefolder):
    im = Image.open(os.path.join(imagefolder, i))
    w,h = im.size
    image_resize = im.resize((mean_width,mean_height), Image.LANCZOS)
# resize the image as the mean width and height 
    image_resize.save(i, "JPEG", quality = 95)
def video_collage_generator():
    video_name = "Video_1.mp4"
    os.chdir(r"opencv-assets-main/CollagePics")
# this video will be saved in this folder
    images = []
    for a in os.listdir("."):
        if a.endswith(".jpg") or a.endswith(".jpeg") or a.endswith(".png"):
        # take only the images with these extentions
            images.append(a)
            # adding the images to the list one by one 
    print(images)
    frame = cv2.imread(os.path.join(".", images[0]))
# we are refering to the first image in the list
    h,w,l = frame.shape
    fourcc = cv2.VideoWriter_fourcc(*"MPEG")
    video = cv2.VideoWriter(video_name, fourcc, 1,(w,h))
    for i in images:
        video.write(cv2.imread(os.path.join(".", i)))
video_collage_generator()
