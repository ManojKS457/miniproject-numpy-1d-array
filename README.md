Student Marks Analysis using NumPy (1D Array)

## Overview

This mini project demonstrates how a **1D NumPy array** can be used to perform data analysis on student marks. It showcases core NumPy operations such as statistical analysis, conditional filtering, and vectorized transformations.

## Objectives

* Use a **1D NumPy array** to store data
* Perform statistical calculations
* Apply grading logic using conditions
* Identify failed students
* Normalize data for comparison

## Technologies Used

* Python
* NumPy

## Project Structure
```
numpy_1d_project/
│── main.py          # Entry point
│── data.py          # Stores 1D array
│── analysis.py      # Functions for analysis
│── README.md        # Project documentation
```
## Features Implemented

###  1. Basic Statistics

* Average marks
* Maximum marks
* Minimum marks

### 2. Grade Assignment

* A → ≥ 90
* B → ≥ 75
* C → ≥ 60
* F → < 60

### 3. Failed Students Detection

* Identifies marks below passing criteria

### 4. Topper Identification

* Finds the highest marks

### 5. Normalization

* Scales marks between 0 and 1

## How to Run the Project

### Step 1: Install NumPy

```
pip install numpy
```

### Step 2: Run the program

```
python main.py
```

## Sample Output

```
---- Student Marks Analysis ----
Average: 77.6
Max: 95
Min: 55
Grades: ['B' 'B' 'C' 'A' 'F' 'B' 'B' 'A' 'C' 'B']
Failed: [55]
Topper: 95
Normalized: [ ... ]
```
## Concepts Demonstrated

* 1D Array creation
* Array operations using NumPy
* Boolean masking
* Conditional operations (`np.where`)
* Vectorized computation

## Future Enhancements

* Add data visualization using matplotlib
* Add user input for dynamic data
* Convert into GUI application
* Extend to 2D arrays (multiple subjects)


## Conclusion

This project provides a simple yet effective demonstration of how NumPy can be used for real-world data analysis using 1D arrays. It highlights efficient computation and clean data handling.

---
