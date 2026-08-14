
import cv2

camera = "http://100.113.21.78:8080//video"
cap = cv2.VideoCapture(0)

cap.open(camera)
# DIVX , XVID , MJPG ,X264 , WMV1 , WMV2 -------
fourcc = cv2.VideoWriter_fourcc(*"XVID") # *"XVID"
# It contain 4 parameters , name ,codec ,fps , resolution 
output  = cv2.VideoWriter("output.avi",fourcc,20.0,(640,480))


print("cap")
while cap.isOpened() :
    ret,frame = cap.read()
    if ret == True :
        gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        k = cv2.waitKey(25)
        cv2.imshow("frame",frame)
        cv2.imshow("gray",gray)
        output.write(frame)
        if k==ord("b"):
            break
cap.release()
output.release()
cv2.destroyAllWindows()
