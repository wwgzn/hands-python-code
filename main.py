import cv2
import mediapipe as mp

webcam = cv2.VideoCapture(1)
hand = mp.solutions.hands
Hand = hand.Hands(max_num_hands=1)
mpDraw = mp.solutions.drawing_utils

if webcam.isOpened():
    validacao, frame = webcam.read()
    while validacao:
        validacao, frame = webcam.read()
        frame = cv2.flip(frame, 1)

        imgRGB = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
        results = Hand.process(imgRGB)
        handsPoints = results.multi_hand_landmarks
        h, w, _ = frame.shape
        pontos = []
        if handsPoints:
            for points in handsPoints:
                #print(points)
                mpDraw.draw_landmarks(frame,points,hand.HAND_CONNECTIONS)
                for id,cord in enumerate(points.landmark):
                    cx,cy = int(cord.x*w), int(cord.y*h)
                    #cv2.putText(frame,str(id),(cx,cy),cv2.FONT_HERSHEY_COMPLEX,0.5,(50,255,0),2)
                    pontos.append((cx, cy))

            dedos = [8,12,16,20]
            contador = 0
            if points:
                if pontos[4][0] < pontos[2][0]:
                    contador +=1
                for x in dedos:
                    if pontos[x][1] < pontos[x-2][1]:
                        contador +=1
            print(contador)
        cv2.imshow("Video da webcam", frame)
        key = cv2.waitKey(5)
