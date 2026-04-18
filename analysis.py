import numpy as np
from data import marks

def basic_stats():
    print("Average:", np.mean(marks))
    print("Max:", np.max(marks))
    print("Min:", np.min(marks))

def grades():
    g = np.where(marks >= 90, 'A',
        np.where(marks >= 75, 'B',
        np.where(marks >= 60, 'C', 'F')))
    print("Grades:", g)

def failed():
    print("Failed:", marks[marks < 60])

def topper():
    print("Topper:", np.max(marks))

def normalize():
    norm = (marks - np.min(marks)) / (np.max(marks) - np.min(marks))
    print("Normalized:", norm)