# -*- coding: utf-8 -*-
"""
Created on Wed Mar 18 11:16:26 2026

## Author: Noam Zahav
## ID:324943737
## Author: binyamin kupietzky
## ID:325204998
## Course: advanced to Computer Science with Python
##
## Exercize #1 -- Question 3 
"""

def the_high_grade (grade_a, grade_b):
    """
    

   Parameters
    ----------
    grade_a : str
        The filename containing the grades for the first exam (Moed A). 
        The file should contain lines in the format: ID,grade.
    grade_b : str
        The filename containing the grades for the second exam (Moed B). 
        The file should contain lines in the format: ID,grade.

    Raises
    ------
    TypeError
        If either `grade_a` or `grade_b` is not provided as a string.

    Returns
    -------
    None.
        The function does not return any value. It processes the input files 
        and creates a new file named 'final_grades.csv' containing the 
        highest valid grade for each student.
    """
    if not isinstance(grade_a, str) or not isinstance(grade_b, str):
        raise TypeError("Input files must be strings")
    try:
        old_a = open(grade_a, 'r')
        old_b = open(grade_b, 'r')
        try:
            new = open('final_grades.csv', 'w')
            final_grades = {}
            for old_line in old_a:
                data = old_line.strip().split(",")
                try:
                    grade_int = int(data[-1])
                    if 0 <= grade_int <= 100:
                        final_grades[data[0]] = data
                    else:
                        print(f"Warning: Grade {grade_int} for ID {data[0]} is out of range. Skipping.")
            
                except ValueError:
                        print(f"Warning: Invalid grade format for ID {data[0]}. Skipping.")
            for old_line in old_b:
                 data = old_line.strip().split(",")
                 try:
                     grade_int = int(data[-1])
                     if 0 <= grade_int <= 100:
                         if data[0] in final_grades:
                             old_grade = int(final_grades[data[0]][-1])
                             if grade_int > old_grade:
                                 final_grades[data[0]] = data
                         else:
                            final_grades[data[0]] = data
                     else:
                         print(f"Warning: Grade {grade_int} for ID {data[0]} is out of range. Skipping.")
             
                 except ValueError:
                         print(f"Warning: Invalid grade format for ID {data[0]}. Skipping.")
            for tz, student_data in final_grades.items():
                new.write(",".join(student_data).strip() + "\n")
        
            
          
        finally:
                 old_a.close()
                 old_b.close()
                 new.close()
                 print("the files have been closed")
    except IOError as e:
        # e.filename יכיל אוטומטית את שם הקובץ הספציפי שגרם לשגיאה
        print(f"Cannot update grades in {e.filename} due to IO error")
             
             
             
if __name__ == "__main__":
    the_high_grade('moed_a.csv', 'moed_b.csv')
                        
                        
    
            