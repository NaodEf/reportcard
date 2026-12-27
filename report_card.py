name="naod"
year=2
height=1.75
header="Hello there"
print(header.upper().center(80))
print(f"My name is {name} and I am a year {year} student. I am conducting a survey on students grading and I want you to collaborate. Please provide your scores in the following questionaire: ")
mathematics = int(input("Mathematics: "))
physics = int(input("Physics: "))
economics = int(input("Economics: "))
inclusiveness = int(input("Inclusiveness: "))
psychology = int(input("Psychology: "))
average = (mathematics+physics+economics+inclusiveness+psychology)/5
if average>=90:
    print(f"Thank you for your collaboration, I have reviewed your scores and your average is {average}. So based on this score your grade is A which shows you study consistently, understand the core concepts deeply, and turn in thorough, well-crafted work ahead of deadlines.")

elif average>=80:
     print(f"Thank you for your collaboration, I have reviewed your scores and your average is {average}. So based on this score your grade is B which shows you put in solid effort and grasp most of the material well, only missing a few minor details or advanced points.")
elif average>=70:
     print(f"Thank you for your collaboration, I have reviewed your scores and your average is {average}. So based on this score your grade is C which shows you do enough to meet the basic requirements and pass the class, though you may skip deeper review or struggle with harder topics.")
elif average>=60:
     print(f"Thank you for your collaboration, I have reviewed your scores and your average is {average}. So based on this score your grade is D which shows you fall behind on assignments or only grasp the bare minimum, leaving you at risk of failing without extra support.")
else:
     print(f"Thank you for your collaboration, I have reviewed your scores and your average is {average}. Yeah, that is a really low mark you are going to have to start putting in some serious hours to turn that around.")