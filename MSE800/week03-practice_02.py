## Author: JindongLiu    Date：2026-11-30
## Grade Classifier

class Grade:
    def __init__(self,list_score):
        self.list_score = list_score

    def judge_grade_loop(self):
        # for loop
        for i in self.list_score:
            grade = self.judge_grade(i)
            print(f"score is {i}, grade is {grade}\n")
           

    def judge_grade(self,personal_score):

        if personal_score >= 90 :
         return "A"
        elif 80 <= personal_score < 90:
            return "B"
        elif 70 <= personal_score < 80:
            return "C"
        elif 60 <= personal_score < 70:
            return "D"
        else:
            return "F"
        
# define a function used to be called after.(Outside the class)
def main():
    score_list_input = input("enter your score_list(format is 1,2,3): ")
    list_ele_str = score_list_input.split(",")
    
    # define a new list that acceptes new float type elements.
    score_list_float = list()
   
    ## covnert the str type element into the 2decimal float type element.
    for i in list_ele_str:
        score_list_float.append(round(float(i),2))

    grade = Grade(score_list_float)
    grade.judge_grade_loop()

## start position
if __name__ == "__main__":
    main()