# Pythonda sınıf kullanarak bir quiz uygulaması yapalım.

class Question:

    def __init__(self,text,answer,choices):
        self.text = text
        self.answer = answer
        self.choices = choices

    def checkAnswer(self,answer):
        return answer == self.answer

class Quiz:
    def __init__(self,questions):
        self.questions = questions
        self.correct = 0
        self.questionIndex = 0

    def getQuestion(self):
        return self.questions[self.questionIndex]

    def askQuestion(self):
        index = self.questionIndex
        question = self.getQuestion()
        print(f"Kalan soru sayısı: {len(self.questions) - index}".center(100, "*"))
        print(f"{index+1}. Soru: {question.text}\nŞıklar:")
        for choice in question.choices:
            print(choice)
        isCorrect = question.checkAnswer(input("Cevabınız: ").strip().lower())
        if isCorrect:
            print("Doğru cevap")
            self.correct += 1
        else:
            print("Yanlış cevap")
        self.nextQuestion()
    
    def nextQuestion(self):
        self.questionIndex += 1
        if self.questionIndex < len(self.questions):
            self.askQuestion()
        else:
            print(f"Sorular bitti. Doğru sayınız: {self.correct}")

q1 = Question("(2+1)*4", "c", ["a) 6", "b) 7", "c) 12", "d) 10"])
q2 = Question("(2+2)*4", "d", ["a) 10", "b) 8", "c) 12", "d) 16"])
q3 = Question("(2+3)*4", "b", ["a) 14", "b) 20", "c) 12", "d) 10"])

quiz = Quiz([q1,q2,q3])
quiz.askQuestion()