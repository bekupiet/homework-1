"""
Created on Tue Mar 17 22:31:29 2026

## Author: Noam Zahav
## ID:324943737
## Author: binyamin kupietzky
## ID:325204998
## Course: advanced to Computer Science with Python
##
## Exercize #1 -- Question 2 
"""

def simple_sent_analysis (in_file):
    '''
    

    Parameters
    ----------
    in_file : txt file
        the file that is being analyxed.

    Returns
    -------
    dict 
        with the number of happy words and number of sad words
    
        
    our code counts the number of happy words and sad words. it returns the number of iterrations of each word 
    in a Dictionary. 

    '''
    try:
        with open(in_file, 'r') as file:
            d = {'happy': 0, 'sad': 0}
            data = file.read()
            words = data.split()
            for word in words:
                word = word.strip("1234567890!@$,-;?")
                word = word.lower()
                if word == "happy":
                    d["happy"] += 1
                if word == "sad":
                    d["sad"] += 1
            return d    
    except IOError:
        print(f"Cannot classified {in_file} due to IO error")
        return dict() 
    
    
if __name__ == "__main__":
    result = simple_sent_analysis("q2_input_example_1.txt")
    print("The dictionary result is:")
    print(result)





# %runfile 'C:/Users/noamz/OneDrive/Desktop/לימודים/סמסטר ב/מחשבים/תרגיל 1 2.py' --wdir
# The dictionary result is:
# {'happy': 2, 'sad': 2}