import random, math, time, cv2

class AnswerBubble:
    def __init__(self,text,correct,w,h):
        self.answer=text
        self.correct=correct
        self.x=random.randint(80,w-80)
        self.y=h
        self.vx=random.uniform(-3,3)
        self.vy=random.uniform(-20,-15)
        self.g=.45
        self.r=45
        self.sliced=False
        self.slice_time=0

    def update(self):
        if self.sliced:return
        self.vy+=self.g
        self.x+=self.vx
        self.y+=self.vy

    def draw(self,frame):
        if self.sliced:return
        cv2.circle(frame,(int(self.x),int(self.y)),self.r,(255,180,0),-1)
        cv2.circle(frame,(int(self.x),int(self.y)),self.r,(255,255,255),2)
        cv2.putText(frame,str(self.answer),(int(self.x-18),int(self.y+8)),cv2.FONT_HERSHEY_SIMPLEX,.7,(255,255,255),2)

    def check_slice(self,trail):
        for p in trail:
            if p and math.dist((self.x,self.y),p)<self.r:
                self.sliced=True
                self.slice_time=time.time()
                return True
        return False
