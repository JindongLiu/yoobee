## BMI Calculator and Interpretation 计算器和解释
# weight(kg)/height(m)**2   

class BMI:
    def __init__(self,weight,height):
        self.weight = weight    
        self.height = height

    # calculater bmi score 
    def calculate_score(self):
         return round(self.weight/(self.height*self.height),1) # round 1 decimal
    
    # interpret bmi category
    def interpret_category(self):
          
          bmi_score = self.calculate_score()

          if bmi_score < 18.5 :
               return "Underweight"
          elif 18.5 <= bmi_score <= 24.9:
               return "Normal Weight"
          elif 25 <= bmi_score <= 29.9:
               return "Overweight"
          else :
               return "Obese"
          
## define Function (out of class) call 
def main():
    weight = float(input("Please enter your weight(kg):"))
    height = float(input("Plese enter your height(m):"))

    bmi = BMI(weight,height)
    score =bmi.calculate_score()
    category = bmi.interpret_category()
    print(f"Your BMI score is: {score}, and Category is: {category}.")


## main run
if __name__ == "__main__":
    main()


  
        