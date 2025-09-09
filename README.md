<a name="readme-top"></a>

# 



Skip To Content
Dashboard

    Kevin Bell
    Account

Dashboard
Courses
Calendar
Inbox
History
Kaltura
My Media

    Help


      


    CS 5580 ONL Fall 2025 24806Assignments

Fall 2025

    Home
    Announcements
    Modules
    Assignments
    Discussions
    Quizzes
    Grades
    9
    Syllabus
    Pages
    Files
    People
    Chat
    Starfish
    Student Resources
    Course Evaluations
    Zoom
    Lucid (Whiteboard)
    VitalSource Course Materials
    Simple Syllabus

🎯 Module 3 - Data Mapping and Reduction
🎯 Module 3 - Data Mapping and Reduction
Due: Sun Sep 14, 2025 11:59pmDue: Sun Sep 14, 2025 11:59pm
Ungraded, 100 Possible Points100 Points Possible
Attempt
Submitted on Sep 9, 2025 1:47pmSubmitted on Sep 9, 2025 1:47pm
NEXT UP: Review Feedback
Attempt 1 Score:N/A
Unlimited Attempts Allowed

📜 Instructions

Follow these instructions to complete the assignment effectively.

This task requires you to engage with the Pandas library in Python 3.

This is the second of two assignments that introduce you to the Pandas library.

Hard-coding any answer automatically constitutes a zero for the entire assignment.

 

The following video is an introduction to how to iterate over data in Pandas:

Code used in the video: food_example.py

Download food_example.py

Data used in the video:

    From: https://www.kaggle.com/datasets/nabihazahid/foodpanda-analysis-dataset-2025 

Links to an external site.
Download: Foodpanda Analysis Dataset.csv

    Download Foodpanda Analysis Dataset.csv

 

 

🏆 Goals

    Understand the fundamentals of Pandas.
    To gain practical experience using Data Mapping and Reduction.
    Get greater first-hand basic skills in data manipulation.

📋 Requirements

    Turn in a single Python 3 file with the extension .py to Canvas by the due date. For example, turn in assignment3.py.
    Data:

For this assignment, we will get data from the following link: https://www.kaggle.com/muonneutrino/us-census-demographic-data

Here is the zip file just in case: us-census-demographic-data.zip

Download us-census-demographic-data.zip

The first page generally explains the data.

To get more information and download the data you will need to click the "Data" link (to the right of the "Overview" link).

The Overview page explains generally what the dataset is.

It also goes so far as to suggest reading the dataset with encoding='latin-1'.

More information about where the census tract is can be found at the following link: https://www.census.gov/geographies/reference-maps/2020/geo/2020pl-maps/2020-census-tract.html

Links to an external site.

 
Specifics

Your assignment is to do the following:

    Part 1: Find the State with the highest density of each of the race categories (e.g.Hispanic, White, Black, Native, Asian, Pacific) - (6 answers). Please note that "Puerto Rico" is not a state even though it is in the data.
    Part 2: Report which state has the following (2 answers):
        Highest Unemployment (percentage - based on the 'Unemployment' column)
        Lowest Unemployment (percentage - based on the 'Unemployment' column)
    Part 3: Report the census tract(s) that have drastic income inequality. Specifically, report the Census Tract, County, State and races (which are greater than 1%) that have the following properties (0 to many answers):
        Average Income is greater or equal to $50,000. ("Income" is based on the 'Income' column, not the 'IncomePerCap' column.)
        Average poverty is greater than 50%.
    Part 4: Report the census tract(s) that are mostly feminine. Specifically, report the Census Tract, County, State and races (which are greater than 1%) that have the following properties (0 to many answers):
        Percentage of women (based on total population) is greater than 57%
        The total population is at least 10,000.
    Part 5: Report the census tract(s) that are the most diverse racially. Specifically, report the Census Tract, County, State and races (which are greater than 1%) that have the following properties (0 to many answers):
        Of the six (6) race categories at least four of them each have 15%. For example, White is 25%, Black is 16%, Hispanic is 18%, Pacific is 20%.

 

Example output for parts 3, 4, and 5:

Supposing that census tracts 1001020100 and 1001020400 met a criteria, the following would be part of the raw data from the file:
CensusTract 	State 	County 	TotalPop 	Men 	Women 	Hispanic 	White 	Black 	Native 	Asian 	Pacific
1001020100 	Alabama 	Autauga 	1948 	940 	1008 	0.9 	87.4 	7.7 	0.3 	0.6 	0
1001020400 	Alabama 	Autauga 	4423 	2172 	2251 	10.5 	82.8 	3.7 	1.6 	0 	0

The following would be an acceptable way to present the data:

CensusTract State       County  races
1001020100 Alabama Autauga White: 87.4 Black: 7.7
1001020400 Alabama Autauga Hispanic: 10.5 White: 82.8 Black: 3.7 Native: 1.6
 
Files and Assumptions

You will only turn in your Python 3 code.

You may assume that "acs2015_census_tract_data.csv" and "acs2015_county_data.csv" will be in the same directory that I will place your Python code. Those files will be completely unchanged from the original download.
 
Your Output

Please print your name.

Please label your output. For example (not the correct answers!):

Example:
Name: John Doe

Part 1:
White: Texas
Hispanic: Vermont
etc.

Part 2:
Highest Unemployment: Utah
Lowest Unemployment: Idaho

Part 3:
CensusTract State       County  races
1001020100 Alabama Autauga White: 87.4 Black: 7.7
1001020400 Alabama Autauga Hispanic: 10.5 White: 82.8 Black: 3.7 Native: 1.6

Part 4:

ect.
Module 3 - Mapping and Reduction Rubric		
Module 3 - Mapping and Reduction Rubric
Criteria	Ratings	Pts
Name printed out.
	
5 pts
Full Marks
0 pts
No Marks
	
/ 5 pts
Part 1 is correct for all six States.
	
15 pts
All 6 states are correct
12 pts
Only 5 states are correct
11 pts
Only 4 states are correct
9 pts
Only 3 states are correct
6 pts
Only 2 states are correct
3 pts
Only 1 states is correct
0 pts
No states are correct
	
/ 15 pts
Part 2 is correct for both States.
	
20 pts
Both states are correct
12 pts
Only one state is correct
0 pts
No states are correct
	
/ 20 pts
Part 3 reports the correct census tract(s) for income inequality.
	
20 pts
All of the census tract(s) are correct.
12 pts
Fewer than all, but more than none of the census tracts are correct
0 pts
No census tract(s) are correct
	
/ 20 pts
Part 4 reports the correct census tract(s) that are mostly feminine.
	
20 pts
All of the census tract(s) are correct.
12 pts
Fewer than all, but more than none of the census tracts are correct
0 pts
No census tract(s) are correct
	
/ 20 pts
Part 5 reports the correct census tract(s) that are the most diverse racially.
	
20 pts
All of the census tract(s) are correct.
12 pts
Fewer than all, but more than none of the census tracts are correct
0 pts
No census tract(s) are correct
	
/ 20 pts
Total Points: 0
kevinBellAssignment3.py

--------------------------------------------------------------------------------------------------------------------------
== We're Using GitHub Under Protest ==

This project is currently hosted on GitHub.  This is not ideal; GitHub is a
proprietary, trade-secret system that is not Free and Open Souce Software
(FOSS).  We are deeply concerned about using a proprietary system like GitHub
to develop our FOSS project. I have a [website](https://bellKevin.me) where the
project contributors are actively discussing how we can move away from GitHub
in the long term.  We urge you to read about the [Give up GitHub](https://GiveUpGitHub.org) campaign 
from [the Software Freedom Conservancy](https://sfconservancy.org) to understand some of the reasons why GitHub is not 
a good place to host FOSS projects.

If you are a contributor who personally has already quit using GitHub, please
email me at **bellKevin@pm.me** for how to send us contributions without
using GitHub directly.

Any use of this project's code by GitHub Copilot, past or present, is done
without our permission.  We do not consent to GitHub's use of this project's
code in Copilot.

![Logo of the GiveUpGitHub campaign](https://sfconservancy.org/img/GiveUpGitHub.png)

<p align="right"><a href="#readme-top">back to top</a></p>
