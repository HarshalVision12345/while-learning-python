# lecture - 01 
# import cv2 # openCv use as cv2 in python 

# img1 = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg",1)
# img1 = cv2.resize(img1,(1550,850)) #width,heigth
# print(img1)
# cv2.imshow("original",img1)

# # cv2.imread_GrayScale : loads image in grayscale mode 
# img2 = cv2.imread("C:\\Users\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg",0)
# img2 = cv2.resize(img2,(1550,850))
# print(img2)
# cv2.imshow("gray scale",img2)

# # cv2.imread_unchanged : loads image as such including alpha channels 
# img3 = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg",-1)
# img3 = cv2.resize(img3,(1550,850))
# img3 = cv2.flip(img3,0)#it accept all 3 parameters(0,1,-1)
# print(img3)
# cv2.imshow("unchanged",img3)


# cv2.waitKey()
# cv2.destroyAllWindows()


# # Image conversion project coloured image into gray scale.
# import cv2 

# img4 = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg",0)
# img4 = cv2.resize(img4,(1550,700))
# print(img4)
# cv2.imshow("Coverted Image",img4)
# k = cv2.waitKey()

# if (k==ord("s")) :
#     cv2.imwrite("C:\\Users\\HARSHAL\\OneDrive\\Desktop\\output.png",img4)
# else : 
#     cv2.destroyAllWindows()


# lecture - 02
# import cv2 

# cap = cv2.VideoCapture("C:\\Users\\HARSHAL\\Downloads\\VID-20250509-WA0005.mp4")
# print("cap",cap)

# while True :
#     ret,frame = cap.read()
#     frame = cv2.resize(frame,(1000,750))
#     gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
#     k = cv2.waitKey(10)
#     cv2.imshow("frame",frame)
#     cv2.imshow("gray",gray)
#     if k==ord("b"):
#         break

# cap.release()
# cv2.destroyAllWindows()


# Now we capture video from webcam and save into memory :------------
# import cv2
# cap = cv2.VideoCapture(0)

# # DIVX , XVID , MJPG ,X264 , WMV1 , WMV2 -------
# fourcc = cv2.VideoWriter_fourcc(*"XVID") # *"XVID"
# # It contain 4 parameters , name ,codec ,fps , resolution 
# output  = cv2.VideoWriter("output.avi",fourcc,20.0,(640,480))


# print("cap")
# while cap.isOpened() :
#     ret,frame = cap.read()
#     if ret == True :
#         gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
#         k = cv2.waitKey(25)
#         cv2.imshow("frame",frame)
#         cv2.imshow("gray",gray)
#         output.write(frame)
#         if k==ord("b"):
#             break
# cap.release()
# output.release()
# cv2.destroyAllWindows()


# lecture - 03 ----------------------------

# How to use andriod device camera as webcam in opencv :-------------------------
# import cv2 

# camera ="http://192.168.1.7:8080//video"

# cap = cv2.VideoCapture(0,cv2.CAP_DSHOW) #cv2.cap_dshow ka use humlog tab karenge jab warning aye tab
# cap.open(camera)

# # DIVX , XVID , MJPG ,X264 , WMV1 , WMV2 -------
# fourcc = cv2.VideoWriter_fourcc(*"XVID") # *"XVID"
# # It contain 4 parameters , name ,codec ,fps , resolution 
# output  = cv2.VideoWriter("output.mp4",fourcc,20.0,(640,480))


# print("cap")
# while cap.isOpened() :
#     ret,frame = cap.read()
#     if ret == True :
#         frame = cv2.resize(frame,(700,700))
#         gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
#         k = cv2.waitKey(25)
#         cv2.imshow("frame",frame)
#         cv2.imshow("gray",gray)
#         output.write(frame)
#         if k==ord("b"):
#             break
# cap.release()
# output.release()
# cv2.destroyAllWindows()


# Lecture - 04 ---------------------------(project 01)

# import cv2 as c
# import pyautogui as p 
# import numpy as np 

# # create resolution :------------------
# rs = p.size()

# # file name in which we store recording ----------------------
# fn = input("enter the path and name of file ")

# # fix the frame rate ------
# fps = 30.0


# fourcc = c.VideoWriter_fourcc(*"XVID")
# output = c.VideoWriter(fn,fourcc,fps,rs)

# # create recording module --------------------
# c.namedWindow("Live_Recording",c.WINDOW_NORMAL)
# c.resizeWindow("Live_Recording",(600,400))

# while True :
#     img = p.screenshot()
#     f = np.array(img)
#     f = c.cvtColor(f,c.COLOR_BGR2RGB)
#     output.write(f)
#     c.imshow("Live_Recording",f)
#     if c.waitKey(1) == ord("b"):
#         break 
# output.release()
# c.destroyAllWindows()

# Break video into Multiple Images and Store in a folder -----------------
# import cv2 


# vidcap = cv2.VideoCapture("C:\\Users\\HARSHAL\\Downloads\\VID-20250509-WA0005.mp4")
# ret,image = vidcap.read() #READ THE VIDEO 
# count = 0 
# while True :    
#     if ret == True :
#         cv2.imwrite("C:\\Users\\HARSHAL\\OneDrive\\Desktop\\python\\frames\\imgN%d.jpg"%count,image)
#         vidcap.set(cv2.CAP_PROP_POS_MSEC,(count**100))
#         ret,image = vidcap.read()
#         cv2.imshow("res",image)

#         count += 1 
#         if cv2.waitKey(1)  & 0xFF == ord("b"):
#             break
#             cv2.destroyAllWindows()
# vidcap.release()
# cv2.destroyAllWindows()


# lecture - 05 -----------------
# Drawing fucntion in opencv 

# import numpy as np 
# import cv2  

# # img = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg",1)
# # img = cv2.resize(img,(600,700))

# # img = np.zeros([512,512,3],np.uint8)*255 #for black screen 


# # img = np.ones([512,512,3],np.uint8)*255 # for white screen 

# # Here line accept 5 parameter (img,starting,ending,color,thickness)
# img = cv2.line(img,(0,0),(200,200),(154,92,424),5) #color formate BGR

# # Arrowed line accept 5 parameter (img ,starting , ending ,color ,thickness)
# img = cv2.arrowedLine(img,(0,125),(255,255),(255,0,125),10)

# # Rectangle - accept  parameter  (img, starting_cordinate , ending_cordinate , color , thickness)
# img = cv2.rectangle(img,(384,10),(510,128),(128,0,255),8) #if we take thickness = (-1) then it fill the rectangle 

# # Circle - accept(img , starting_cordinate ,radius , color , thickness )
# img = cv2.circle(img,(447,125),63,(214,255,0),5) #If we give negative value of thickness then it will fill the circle . 

# font = cv2.FONT_HERSHEY_COMPLEX
# # Puttext - accept (img,text,starting_cordinate,font,fontsize,color,thickness,linetype)
# img = cv2.putText(img,"ROBOT",(20,500),font,4,(0,125,255),10,cv2.LINE_AA)

# # ellipse - accept(img , star_cor , (lenght,height),color,thickness)
# img = cv2.ellipse(img,(400,600),(100,50),0,0,360,125,5)




# cv2.imshow("res",img)
# cv2.waitKey()
# cv2.destroyAllWindows()

# lecture -06 -------------------------
# Draw date , time and figures on video -----------------------------------

# import cv2 
# import datetime 

# cap = cv2.VideoCapture("C:\\Users\\HARSHAL\\Downloads\\VID-20250509-WA0005.mp4")
# print("cap",cap)

# print("WIDTH ==",cap.get(3)) # 3 for width 
# print("HEIGHT ==",cap.get(4)) # 4 for height 

# while True:
#     ret,frame = cap.read()
#     frame = cv2.resize(frame,(800,600))
#     font = cv2.FONT_HERSHEY_TRIPLEX
#     text = "Height : " + str(cap.get(4)) + "Width : " + str(cap.get(3))
#     frame = cv2.putText(frame,text,(10,20),font,1,(0,155,255),1,cv2.LINE_AA)
#     date_data = "Date :" + str(datetime.datetime.now())
#     frame = cv2.putText(frame,date_data,(20,50),font,1,(100,255,255),1,cv2.LINE_AA)
#     cv2.imshow("video",frame)
#     k = cv2.waitKey(25)
#     if k == ord("b"):
#         break

# cap.release()
# cv2.destroyAllWindows()

# lecture - 07 ------------------------------------------
# Mouse callback function ------------------------------------------------

# import cv2 
# import numpy as np 

# def draw(event , x , y ,flags , param ):
#     print("x=",x)
#     print("y=",y)
#     print("flags=",flags)
#     print("event=",event)
#     print("param=",param)
#     if event == cv2.EVENT_LBUTTONDBLCLK :
#         cv2.circle(img,(x,y),100,(125,0,255),5)
#     if event == cv2.EVENT_RBUTTONDBLCLK:
#         cv2.rectangle(img,(x,y),(x+100,y+75),(125,125,255),2)

# cv2.namedWindow(winname="res")

# img = np.zeros((512,512,3),np.uint8)
# cv2.setMouseCallback("res",draw)

# while True :
#     cv2.imshow("res",img)
#     if cv2.waitKey(1) & 0xFF == 27 :
#         break 

# cv2.destroyAllWindows()

# Create a function which help to find cordinate of any pixel and its color ----------------------------------
# import cv2 
# import numpy as np 
# def mouse_event(event,x,y,flg,param) :
#     print("x=",x)
#     print("y=",y)
#     print("flags=",flg)
#     print("event=",event)
#     print("param=",param)
#     font = cv2.FONT_HERSHEY_COMPLEX
#     if event == cv2.EVENT_LBUTTONDOWN:
#         print(x,',',y)

#         cord = "."+str(x)+','+str(y)
#         cv2.putText(img,cord,(x,y),font,1,(155,125,100),2)
#         cv2.imshow("image",img)

#     if event == cv2.EVENT_RBUTTONDOWN :
#         b = img[y,x,0] #for blue channel is zero 
#         g = img[y,x,1] #for green channel is one 
#         r = img[y,x,2] #for red channel is two 

#         color_bgr = "."+str(b)+','+str(g)+','+str(r)
#         cv2.putText(img,color_bgr,(x,y),font,1,(152,255,130),2)
#         cv2.imshow("image",img)

# cv2.namedWindow(winname="res")

# # img = np.zeros((512,512,3),np.uint8)
# img = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg",1)
# cv2.setMouseCallback("res",mouse_event)

# while True :
#     cv2.imshow("res",img)
#     if cv2.waitKey(1) & 0xFF == 27 :
#         break 

# cv2.destroyAllWindows()

# lecture - 07 

# import cv2 
# import numpy as np 

# def nothing(X):
#     pass

# # BLANK --------------------------
# img = np.zeros((300,512,3),np.uint8)
# cv2.namedWindow("Color Picker")

# # create switch -------------------------------
# s1 = "0:OFF\n1:ON"
# cv2.createTrackbar(s1,"Color Picker",0,1,nothing)

# # creating for RGB --------------
# cv2.createTrackbar("R","Color Picker",0,255,nothing)
# cv2.createTrackbar("G","Color Picker",0,255,nothing)
# cv2.createTrackbar("B","Color Picker",0,255,nothing)

# while True :
#     cv2.imshow("Color Picker",img)
#     k = cv2.waitKey(1) & 0XFF
#     if k == 27: # FOR EXIT 
#         break 


#     # now get trackbar positions 
#     s = cv2.getTrackbarPos(s1,"Color Picker")
#     r = cv2.getTrackbarPos("R","Color Picker")
#     g = cv2.getTrackbarPos("G","Color Picker")
#     b = cv2.getTrackbarPos("B","Color Picker")


#     if s == 0 :
#         img[:] = 0
#     else :
#         img[:] = [r,g,b]

# cv2.destroyAllWindows()

# lecture - 08 -------------------
# IMAGE OPERATIONS WITH PIXEL AND CORDINATES ---------------------------------------
# import cv2 
# import numpy as np 
# # read as image 
# img = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg",1)
# img = cv2.resize(img,(400,400))
# # print("shape =",img.shape) #return a tuple of number of rows , coloums , channel 
# # print("NO. of pixel = ",img.size)# return number of pixel 
# # print("datatype =",img.dtype)
# # print("imagetype =",type(img))

# # now try to spilt an image ----
# # split - return 3 channels of your image which is blue , green , red 

# # print(cv2.split(img))

# b,g,r = cv2.split(img)

# # cv2.imshow("blue",b)
# # cv2.imshow("green",g)
# # cv2.imshow("red",r)
# # cv2.imshow("Original",img)

# # now if you want to mix the channels then use merge ----------------------
# mr1 = cv2.merge((r,g,b))
# cv2.imshow("rgb",mr1)
# cv2.imshow("original",img)

# mr2 = cv2.merge((g,b,r))
# cv2.imshow("gbr",mr2)



# cv2.waitKey()
# cv2.destroyAllWindows()


# lecture - 09 ------------------
# in this video we talk about region of interest (ROI)--------------------------------------------------
# import cv2 
# import numpy as np 

# img = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg",1)
# img = cv2.resize(img,(800,800))

# # ROI - region of interest
# # 120,170   190,240
# # [(y1:y2),(x1:x2)]
# # y = 70 , x = 70
# roi = img[170:240,120:190]

# # now passing data into img --------------------
# img[170:240,191:261] = roi
# img[170:240,49:119] = roi

# # cv2.imshow("head",roi)
# cv2.imshow("img",img)
# cv2.waitKey()
# cv2.destroyAllWindows()

# lecture - 10 --------------------
# Creating image border -------------------
# with help of cv2  .copyMakeBorder() function. 
# it take parameter like (img,border_width(4sides),bordertype,val_border)
# border_width = top , bottom , right , left 



# import cv2 
# import numpy as np 

# img = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg",1)
# img = cv2.resize(img,(800,800))

# # creating image border -------------------------
# brdr = cv2.copyMakeBorder(img,10,10,5,5,cv2.BORDER_CONSTANT,value=[255,0,125])



# cv2.imshow("img",brdr)
# cv2.waitKey()
# cv2.destroyAllWindows()


# lecture - 11 ----------------
# Image blending with open cv -------------------------------------------------->
# here we use two function cv2.add() , cv2.addWeighted
# Blending means addition of two images 
# if you want to blend two images then both have size 


# import cv2 
# import numpy as np 
# img1 = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg")
# img1 = cv2.resize(img1,(500,700))
# img2 = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\IMG_20230912_212137 (1).jpg")
# img2 = cv2.resize(img2,(500,700))

# cv2.imshow("img1",img1)
# cv2.imshow("img2",img2)

# # now perform blending --------------
# result = img2 +img1 #numpy addition in this we get module between value 
# cv2.imshow("result",result)

# # recommended to use cv2.add() function -----------------
# result = cv2.add(img1,img2)ff
# cv2.imshow("result",result)

# sum of both the weight => wt1+wt2 = 1(max)
# function cv2.addWeight(img1 ,wt1 , img2 , wt2 , gama_val)
# result = cv2.addWeighted(img1,0.3,img2 , 0.7,0)
# cv2.imshow("result==",result)

# cv2.waitKey(0)
# cv2.destroyAllWindows()


# lecture - 12 ---------------------------------------------
# project on image blending using trackbars ---------------------------------------------

# import cv2 
# import numpy as np 

# img1 = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg")
# img1 = cv2.resize(img1,(500,700))

# img2 = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\IMG_20230912_212137 (1).jpg")
# img2 = cv2.resize(img2,(500,700))

# cv2.imshow("img1",img1)
# cv2.imshow("img2",img2)

# def blend(x) :
#     pass

# img = np.zeros([400,400,3],np.uint8)
# cv2.namedWindow("win") # create track bar windows 
# cv2.createTrackbar("alpha","win",1,100,blend)

# switch = '0 : OFF \n 1 : ON' #create switch for invoke the trackbars 
# cv2.createTrackbar(switch,"win",0,1,blend) # create track bar for switch 


# while True :
#     s = cv2.getTrackbarPos(switch,"win")
#     a = cv2.getTrackbarPos("alpha","win")
#     n = float(a/100)
#     print(n)

#     if s == 0 :
#         dst = img[:]
#     else :
#         dst = cv2.addWeighted(img1,1-n,img2,n,0)
#         cv2.putText(dst,str(a),(20,50),cv2.FONT_ITALIC,2,(0,125,255),2)
#     cv2.imshow("dst",dst)
#     k = cv2.waitKey(1) & 0XFF
#     if k == 27:
#         break
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# lecture - 13 ------------------------------------------------------------------
# Bitwise operations includes AND , OR , NOT or XOR 
# It is most importantg for use for various purpose like masking 
# and find roi(region of interest) which is in complex shape 

# import cv2 
# import numpy as np 

# img1 = np.zeros((250,500,3),np.uint8)
# img1 = cv2.rectangle(img1,(150,100),(200,250),(255,255,255),-1)

# img2 = np.zeros((250,500,3),np.uint8)
# img2 = cv2.rectangle(img2,(10,10),(170,190),(255,255,255),-1)

# cv2.imshow("img1",img1)
# cv2.imshow("img2",img2)

# bitwise and -----------------------------
# bitAnd = cv2.bitwise_and(img1,img2)
# cv2.imshow("new",bitAnd)

# bitwise or --------------------------------
# bitOr = cv2.bitwise_or(img1,img2)
# cv2.imshow("newmew",bitOr)

# bitwise not ---------------------------------
# bitNot = cv2.bitwise_not(img1,img2)
# cv2.imshow("new",bitNot)

# bitwise XOR -----------------------------------
# bitXor = cv2.bitwise_xor(img1,img2)
# cv2.imshow("bitxor",bitXor)


# cv2.waitKey()
# cv2.destroyAllWindows()

# lecture - 14 --------------------------------------------------
# HSV ------------------------> Hue Saturation Value 
# HSV also known as HSL (Hue Saturation Lightness)

# detect color in image -------------------------------------------
# import cv2 
# import numpy as np 

# frame = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg")
# frame = cv2.resize(frame,(500,500))

# while True :
#     hsv = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
#     u_v = np.array([237,186,45])
#     l_v = np.array([89,70,16])

#     # creating mask 
#     mask = cv2.inRange(hsv,l_v,u_v)

#     # filter mask with image 
#     res = cv2.bitwise_and(frame,frame , mask=mask) 

#     cv2.imshow("frame",frame)
#     cv2.imshow("mask",mask)
#     cv2.imshow("res",res)
    

#     key = cv2.waitKey(1)
#     if key == ord("b") :
#         break 

# cv2.destroyAllWindows()


# lecture - 15 -----------------------------------------------

# color detection with trackbars ----------------------

# import cv2
# import numpy as np 

# frame = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg")
# frame = cv2.resize(frame,(600,400))

# def nothing(x):
#     pass

# cv2.namedWindow("Color Adjustment")

# cv2.createTrackbar("Lower_H","Color Adjustment",0,255,nothing)
# cv2.createTrackbar("Lower_S","Color Adjustment",0,255,nothing)
# cv2.createTrackbar("Lower_V","Color Adjustment",0,255,nothing)


# cv2.createTrackbar("Upper_H","Color Adjustment",255,255,nothing)
# cv2.createTrackbar("Upper_S","Color Adjustment",255,255,nothing)
# cv2.createTrackbar("Upper_V","Color Adjustment",255,255,nothing)

# while True :
#     hsv = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)

#     l_h = cv2.getTrackbarPos("Lower_H","Color Adjustment")
#     l_s = cv2.getTrackbarPos("Lower_S","Color Adjustment")
#     l_v = cv2.getTrackbarPos("Lower_V","Color Adjustment")

#     u_h = cv2.getTrackbarPos("Upper_H","Color Adjustment")
#     u_s = cv2.getTrackbarPos("Upper_S","Color Adjustment")
#     u_v = cv2.getTrackbarPos("Upper_V","Color Adjustment")

#     lower_bound = np.array([l_h,l_s,l_v])
#     upper_bound = np.array([u_h,u_s,u_v])

#     mask = cv2.inRange(hsv,lower_bound,upper_bound)

#     # filter mask with image 
#     res = cv2.bitwise_and(frame,frame,mask=mask)

#     cv2.imshow("ORIGINAL",frame)
#     cv2.imshow("mask",mask)
#     cv2.imshow("res",res)

#     k = cv2.waitKey(1)
#     if k == ord("b"):
#         break

# cv2.destroyAllWindows()

# lecture - 16 -------------------------------------------->

# Detection colors using webcam and trackbar 
# import cv2 
# import numpy as np 

# cap = cv2.VideoCapture(0)

# def nothing(x) :
#     pass

# cv2.namedWindow("Color Adjustement")
# cv2.createTrackbar("Lower_H","Color Adjustement",0,255,nothing)
# cv2.createTrackbar("Lower_S","Color Adjustement",0,255,nothing)
# cv2.createTrackbar("Lower_V","Color Adjustement",0,255,nothing)

# cv2.createTrackbar("Upper_H","Color Adjustement",255,255,nothing)
# cv2.createTrackbar("Upper_S","Color Adjustement",255,255,nothing)
# cv2.createTrackbar("Upper_V","Color Adjustement",255,255,nothing)

# while True :
#     _,frame = cap.read() 
#     frame = cv2.resize(frame,(500,600))

#     hsv = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)

#     l_h = cv2.getTrackbarPos("Lower_H","Color Adjustement")
#     l_s = cv2.getTrackbarPos("Lower_S","Color Adjustement")
#     l_v = cv2.getTrackbarPos("Lower_V","Color Adjustement")


#     u_h = cv2.getTrackbarPos("Upper_H","Color Adjustement")
#     u_s = cv2.getTrackbarPos("Upper_S","Color Adjustement")
#     u_v = cv2.getTrackbarPos("Upper_V","Color Adjustement")

#     lower_bound = np.array([l_h,l_s,l_v])
#     upper_bound = np.array([u_h,u_s,u_v])

#     # creating masking -----------------------------------------------------
#     mask = cv2.inRange(hsv,lower_bound,upper_bound)

#     # filter mask with image -----------------------------------------------
#     res = cv2.bitwise_and(frame,frame,mask=mask)

#     cv2.imshow("Original",frame)
#     cv2.imshow("Masking",mask)
#     cv2.imshow("Result",res)

#     k = cv2.waitKey(1)
#     if k == ord("b") :
#         break

# cv2.destroyAllWindows()


# lecture - 17 ------------------------------------->
# Thresholding 
# Thresholing is of 3 type ----------> Simple Threshoding , Adaptive Thresholding , ___________ Thresholding 
# simple Thresholing (img , pixel_thresh,max_thresh_pixel , style)

# import cv2 
# import numpy as np 

# img = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg",0)
# img = cv2.resize(img,(500,500))

# cv2.imshow("Original",img)

# # _,th1 = cv2.threshold(img,50,255,cv2.THRESH_BINARY)
# # _,th2 = cv2.threshold(img,50,255,cv2.THRESH_BINARY_INV)
# _,th3 = cv2.threshold(img,127,255,cv2.THRESH_TRUNC)
# _,th4 = cv2.threshold(img,127,255,cv2.THRESH_TOZERO)



# # cv2.imshow("Thresholing 1",th1)
# # cv2.imshow("Thresholing 2",th2)
# cv2.imshow("Thresholding 3",th3)
# cv2.imshow("Threshoding 4",th4)

# cv2.waitKey(0)
# cv2.destroyAllWindows()

# lecuture - 18------------------------------------------------>

# Adaptive thresholding 
# we use it because simple thresholding not able to handle 
# differents types of low luminous pixels 
# this , the algorithm calculate the threshold for a small regoins of the image . 
# so we get multiple threshold for diff . region in some image 

# Adaptive method ---> it decides how thresholding value is calculated . 
# cv2.ADAPTIVE_THRESH_MEAN_C : 
# cv2.ADAPTIVE_THRESH_GAUSSIAN_C :

# # threshold (img,pixel_thresh , max_thresh_pixel, method , style , no._of_pixel , contact_mean)

# import cv2 
# import numpy as np 

# img = cv2.imread("C:\\Users\\HARSHAL\\Downloads\\Gemini_Generated_Image_iekc51iekc51iekc.jpg",0)
# img = cv2.resize(img,(500,500))


# cv2.imshow("Original",img)

# th2 = cv2.adaptiveThreshold(img,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,11,2)
# th3 = cv2.adaptiveThreshold(img,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY,11,2)


# cv2.imshow("th2",th2)
# cv2.imshow("th3",th3)

# cv2.waitKey(0)
# cv2.destroyAllWindows()



# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


# OPEN CV BY CAMPUSX ---------------------------------------->>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
# import cv2 
# import numpy as np 

# # reading the image --------------> 
# img = cv2.imread("tiger_image.jpeg")
# print(type(img))

# # img_gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

# img_blue = img[:,:,0]
# img_green = img[:,:,1]
# img_red = img[:,:,2]

# new_img = np.hstack((img_blue,img_green,img_red))


# # cv2.imshow("window",img)
# # print(img_gray.shape)
# # cv2.imshow("window",img_gray)
# cv2.imshow("Window",new_img)
# cv2.waitKey(0)

# ----------------------------------------------------------------> 

# RESIZE ------------------------> 

# import cv2
# import numpy as np 

# # reading the image --------------> 
# img = cv2.imread("tiger_image.jpeg")

# img_size = cv2.resize(img,(1550,900))

# print(img_size.shape)
# cv2.imshow("Window",img_size)
# cv2.waitKey(0)

# ---------------------------------------------------------------->
# FLIPING THE IMAGE -------------------------------------> 

# import cv2
# import numpy as np 

# # reading the image --------------> 
# img = cv2.imread("tiger_image.jpeg")

# flip_img1 = cv2.flip(img,0) # it will flip in vertically 
# flip_img2 = cv2.flip(img,1) # it will flip in horizontally

# new_image = np.hstack((flip_img1,flip_img2))

# print(img.shape)
# cv2.imshow("Window",new_image)
# cv2.waitKey(0)

# # ---------------------------------------------------------------->
# # CROPPING THE IMAGE -------------------------------------> 

# import cv2
# import numpy as np 

# # reading the image --------------> 
# img = cv2.imread("tiger_image.jpeg")

# img_crop1 = img[100:300,200:500]
# img_crop2 = img[0:300,0:300]

# print(img.shape)
# cv2.imshow("Window",img_crop2)
# cv2.waitKey(0)

# ---------------------------------------------------------------->
# # SAVING THE IMAGE -------------------------------------> 

# import cv2
# import numpy as np 

# # reading the image --------------> 
# img = cv2.imread("tiger_image.jpeg")

# img_crop1 = img[100:300,200:500]

# cv2.imwrite("Tiger.png",img_crop1)

# print(img.shape)
# cv2.imshow("Window",img_crop1)
# cv2.waitKey(0)


# # ---------------------------------------------------------------->
# # DRAWING SHAPES AND TEXT ON IMAGES -------------------------------------> 

# import cv2 
# import numpy as np 

# # GOOD: Always add dtype=np.uint8 when creating blank images for OpenCV
# img = np.zeros((6000, 6000, 3), dtype=np.uint8)

# #RECTANGLE 
# # cv2.rectangle(img,pt1=(100,100),pt2=(300,300),color=(255,0,0),thickness=3)
# # cv2.rectangle(img,pt1=(100,100),pt2=(300,300),color=(255,0,0),thickness=-1)  # to fill the rectangle 

# #CIRCLE
# # cv2.circle(img,center=(100,400),radius=50,color=(0,0,255),thickness=3)
# # cv2.circle(img,center=(100,400),radius=50,color=(0,0,255),thickness=-1) # to fill the circle

# #LINE 
# # cv2.line(img,pt1=(0,0),pt2=(512,512),color=(0,255,0),thickness=3)

# #TEXT
# cv2.putText(img,org=(500,400),fontScale=4,color=(255,255,0),thickness=2,lineType=cv2.LINE_AA,text="Hello Harshal",fontFace=cv2.FONT_ITALIC)

# cv2.imshow("Windows",img)
# cv2.waitKey(0)


# -------------------------------------------------------------------------------------------------------->
# EVENTS IN OPENCV ------------------------------------------> 

# import cv2 
# import numpy as np 
 
# #read an image 

# def draw(events,x,y,flags,params):
#     if events == 0 :
#         print("mouse moved")
#     elif events == 1 :
#         print("click")
#     else :
#         print("release the mouse")
# cv2.namedWindow(winname="window")
# cv2.setMouseCallback("window",draw)

# img = np.zeros((600,600,3),dtype = np.uint8)

# while True: 
#     cv2.imshow("window",img)

#     if cv2.waitKey(1) & 0XFF == ord('x'):
#         break
# cv2.destroyAllWindows()



# ----------------------------------------------------------------------->

# import cv2 
# import numpy as np 
 
# #read an image 

# def draw(events,x,y,flags,params):
#     if events == 1 :
#         cv2.circle(img,center=(x,y),thickness=-1,radius=50,color=(0,0,255),)
# cv2.namedWindow(winname="window")
# cv2.setMouseCallback("window",draw)

# img = np.zeros((600,600,3),dtype = np.uint8)

# while True: 
#     cv2.imshow("window",img)

#     if cv2.waitKey(1) & 0XFF == ord('x'):
#         break
# cv2.destroyAllWindows()


# ----------------------------------------------------------------------->
# import cv2 
# import numpy as np 
 
# #read an image 
# flag = False
# ix = -1 
# iy = -1

# def draw(events,x,y,flags,params):

#     global flag,ix,iy

#     if events == 1 :
#         flag = True
#         ix = x 
#         iy = y 
#     elif events == 0:
#         if flag == True:
#             cv2.rectangle(img,pt1=(ix,iy),pt2=(x,y),color=(255,0,255),thickness=-1)
#     elif events == 4 :
#         flag = False
#         cv2.rectangle(img,pt1=(ix,iy),pt2=(x,y),color=(255,0,255),thickness=-1)
# cv2.namedWindow(winname="window")
# cv2.setMouseCallback("window",draw)

# img = np.zeros((600,600,3),dtype = np.uint8)

# while True: 
#     cv2.imshow("window",img)

#     if cv2.waitKey(1) & 0XFF == ord('x'):
#         break
# cv2.destroyAllWindows()


# ----------------------------------------------------------------------->

# CROPING IMAGE -------------------------------------------> 

# import cv2
# import numpy as np 

# img = cv2.imread(r"C:\Users\HARSHAL\OneDrive\Desktop\python\tiger_image.jpeg")

# flag = False
# ix = -1 
# iy = -1

# def crop(event,x,y,flags,params):
#     global flag,ix,iy 

#     if event == 1:
#         flag = True
#         ix = x 
#         iy = y
#     # elif event == 0 :
#     #     if flag == True:
#     #         cv2.rectangle(img,pt1=(ix,iy),pt2=(x,y),color=(0,255,0),thickness=1)
#     elif event == 4 :
#         fx = x
#         fy = y
#         flag = False
#         cv2.rectangle(img,pt1=(ix,iy),pt2=(x,y),color=(255,255,255),thickness=2)

#         # croping tool
#         crop_image = img[iy:fy,ix:fx]
#         cv2.imshow("new_window",crop_image)
#         cv2.waitKey(0)


# cv2.namedWindow(winname="Window")
# cv2.setMouseCallback("Window",crop)

# while True :
#     cv2.imshow("Window",img)

#     if cv2.waitKey(1) & 0XFF == ord("x"):
#         break

# cv2.destroyAllWindows()

# ----------------------------------------------------------------------------------------->

# # WROKING WITH VIDEOS ------------------------------------->

# import cv2
# import numpy as np 

# cap = cv2.VideoCapture(0)

# while True:
#     ret,frame = cap.read()

#     img_gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
#     # cv2.imshow("webcame",frame) ## for color image 
#     cv2.imshow("webcame",img_gray)

#     if cv2.waitKey(1) & 0XFF == ord("s"):
#         break 

# cv2.destroyAllWindows()



# RECORDING THE VIDEOS ------------------------------------->

import cv2
import numpy as np 

cap = cv2.VideoCapture(0)
fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter('Output.avi',fourcc,30.0,(640,480))

while True:
    ret,frame = cap.read()
    out.write(frame)

    img_gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    # cv2.imshow("webcame",frame) ## for color image 
    cv2.imshow("webcame",img_gray)

    if cv2.waitKey(1) & 0XFF == ord("s"):
        break 

out.release()
cv2.destroyAllWindows()

