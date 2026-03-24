# -*- coding: utf-8 -*-
"""
Created on Tue Mar 17 22:31:29 2026

## Author: Noam Zahav
## ID:324943737
## Author: binyamin kupietzky
## ID:325204998
## Course: advanced to Computer Science with Python
##
## Exercize #1 -- Question 1 
"""

def update_grades_with_factor (source_text, factor):
    """
    

    Parameters
    ----------
    source_text : file
        the input file that wwe will work with and use to create a new updated file.
    factor : int
        the weight of the factor that will be added to the passing grades.

    Raises
    ------
    TypeError
        if the source isnt a str, or if the factor isnt a int, if the sourec file is empty.
    ValueError
        if the factor isnt between 3 to 5.

    Returns
    -------
    average : int
    
    creates a new file called "grades_after_factor.csv" that has updated grades based on the factor given in the input. 
    returns the new average grade.
    returns an error if:
        1. file isnt a str or is empty
        2. factor isnt a int or smaller then 2 or larger 5
    

    """
    if not isinstance(source_text, str):
        raise TypeError("invald source")
    if not isinstance(factor, int):
        raise TypeError("invald factor")
    if 3 > factor or factor > 5:
        raise ValueError("facotr is too high/low")  
    try:
        old = open(source_text, 'r')
        try:
            new = open("grades_after_factor.csv", 'w')
            avg_grades = []
            for old_line in old:
                data = old_line.split(",")
                grade = int(data[-1])                
                if grade >= 52:
                    grade += factor
                    if grade > 100:
                        grade  = 100
                avg_grades.append(grade)
                data[-1] = str(grade) + "\n"
                new.write(','.join(data)) 
            if len(avg_grades) == 0:
                raise TypeError("the source you gave me is empty")
                # so we dont devide by zero bymistake and crash the code                
            average = sum(avg_grades) / len(avg_grades)
        finally:
                old.close()
                new.close()
                print("the files have been closed")
        return average
    except IOError:
        print(f"Cannot update grades in {source_text} due to IO error")
  
    
  
if __name__ == "__main__":
    source_text = input("what is the source for input file?")
    factor = int(input("how many points should we give the amazing, smart, awesome students? (not more then 5 but not less then 3!)"))
    new_avg = update_grades_with_factor(source_text, factor)
    print(f"the new grade average after your kind free points is: {new_avg}")
    
    
    
    
    

# %runfile 'C:/Users/noamz/OneDrive/Desktop/לימודים/סמסטר ב/מחשבים/תרגיל 1 1.py' --wdir
# what is the source for input file?grades.csv
# how many points should we give the amazing, smart, awesome students? (not more then 5 but not less then3!)4
# the files have been closed
# the new grade average after your kind free points is: 73.75