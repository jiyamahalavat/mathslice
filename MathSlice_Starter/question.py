import random

class Question:
    def __init__(self):
        self.generate()

    def generate(self):
        a=random.randint(2,12)
        b=random.randint(2,12)
        self.question=f"{a} x {b} = ?"
        self.correct=a*b
        wrong=set()
        while len(wrong)<3:
            n=self.correct+random.choice([-9,-7,-5,-3,3,5,7,9])
            if n>0:
                wrong.add(n)
        self.answers=list(wrong)+[self.correct]
        random.shuffle(self.answers)
