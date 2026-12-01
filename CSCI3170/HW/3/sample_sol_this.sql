-- ##################################################
-- START OF QUIZ QUESTIONS
-- SAVE YOUR WORK FREQUENTY
-- ##################################################
-- once complete you may easily run your code as follows
-- e.g., select * from Q1; 
-- ##################################################
-- feel free to add comments/ assumptions/ explainations if your answers dont match exactly
-- ##################################################


----------------------------------------------------
-- Q1: Find a list all unique grades recorded in the database, order in asc.
----------------------------------------------------
create or replace view Q1(grade)
as
--... SQL statements, possibly using other views/functions defined by you ...

GRADE
-----
A
A-
B
B+
B-
C
C+
C-
F

----------------------------------------------------
-- Q2: Find students who do not have/ haven't been assigned an advisor
----------------------------------------------------
create or replace view Q2(id, name)
as
--... SQL statements, possibly using other views/functions defined by you ...

ID	NAME
------- --------
19991	Brandt
54321	Williams
55739	Sanchez
70557	Snow


----------------------------------------------------
--Q3: Find the names of all instructors in the Comp. Sci. department who have taught some course and the course_id.
----------------------------------------------------
create or replace view Q3(name, course_id)
as
--... SQL statements, possibly using other views/functions defined by you ...

NAME                 COURSE_ID
-------------------- ---------
Srinivasan           CS-101
Srinivasan           CS-315
Srinivasan           CS-347
Katz                 CS-101
Katz                 CS-319
Brandt               CS-190
Brandt               CS-190
Brandt               CS-319


----------------------------------------------------
--Q4: Find courses that ran in Fall 2017 and in Spring 2018
----------------------------------------------------
create or replace view Q4(course_id)
as
--... SQL statements, possibly using other views/functions defined by you ...

COURSE_ID
---------
CS-101

----------------------------------------------------
--Q5: Find the number of students enrolling in each section offered in Fall 2017.
----------------------------------------------------
create or replace view Q5(course_id, sec_id, enrolments)
as
--... SQL statements, possibly using other views/functions defined by you ...

COURSE_ID SEC_ID   ENROLMENTS
--------- -------- ----------
CS-101    1                 6
PHY-101   1                 1
CS-347    1                 2


----------------------------------------------------
--Q6: Display the name of all students who have never taken a course. (DO THIS WITH A SUBQUERY)
----------------------------------------------------
create or replace view Q6(name)
as
--... SQL statements, possibly using other views/functions defined by you ...

NAME
--------------------
Snow


----------------------------------------------------
-- Q7: Find a list of ID and name of each student who has taken at least one Comp. Sci. course 
----------------------------------------------------
create or replace view Q7(id, name)
as
--... SQL statements, possibly using other views/functions defined by you ...

ID    NAME
----- --------------------
45678 Levy
00128 Zhang
98765 Bourikas
12345 Shankar
54321 Williams
76543 Brown

----------------------------------------------------
-- Q8: Find number of instructors with the university wide global highest salary
----------------------------------------------------
create or replace view Q8(num_instructor_max_sal)
as
--... SQL statements, possibly using other views/functions defined by you ...

NUM_INSTRUCTOR_MAX_SAL
----------------------
                     1

-- ##################################################
-- end of easy questions, keep going
-- ##################################################


----------------------------------------------------
-- Q9: Find departments where the average instructor salary is higher than the overall university average salary.
----------------------------------------------------
create or replace view Q9(dept_name, avg_dept_salary) 
as
--... SQL statements, possibly using other views/functions defined by you ...

DEPT_NAME       AVG_DEPT_SALARY
--------------- ----------
Comp. Sci.	77333.3333333333
Elec. Eng.	80000.0
Finance		85000.0
Physics		91000.0

----------------------------------------------------
-- Q10: Identify the department(s) with the maximum budget and the department(s) with the minimum budget. Perform this without using the MAX(), MIN(), ORDER BY, or LIMIT clauses.
----------------------------------------------------
create or replace view Q10(dept_name, budget) 
as
--... SQL statements, possibly using other views/functions defined by you ...

DEPT_NAME       BUDGET
--------------- ----------
Finance		120000
History		50000


----------------------------------------------------
-- Q11: Find students who have taken all the courses offered by his/her department
----------------------------------------------------
create or replace view Q11(ID, name, dept_name) 
as
--... SQL statements, possibly using other views/functions defined by you ...

ID    NAME                 DEPT_NAME
----- -------------------- --------------------
76653 Aoi                  Elec. Eng.
23121 Chavez               Finance
19991 Brandt               History
55739 Sanchez              Music
44553 Peltier              Physics

----------------------------------------------------
-- Q12: Find the pairs (a,b) of timeslots that overlap; order matters not.
----------------------------------------------------
create or replace view Q12(time_slot_id, time_slot_id) 
as
--... SQL statements, possibly using other views/functions defined by you ...

TIME_SLOT_ID_A TIME_SLOT_ID_B
-------------- --------------
C              H

----------------------------------------------------
-- Q13: Assuming there is no single room available, find me pairs of rooms that I should book to accommodate 511 students.
----------------------------------------------------
create or replace view Q13(building1, room_number1, capacity1, building2, room_number2, capacity2, total_capacity)
as
--... SQL statements, possibly using other views/functions defined by you ...

BUILDING1       ROOM_NUMBER1 	CAPACITY1	BUIDLING2	ROOM_NUMBER2    CAPACITY2	TOTAL_CAPACITY
----------	----- 		----------- 	----------- 	-------		----------	-----
Packard		101		500		Watson		100		30		530
Packard		101		500		Watson		120		50		550
Packard		101		500		Taylor		3128		70		570


----------------------------------------------------
-- Q14: Find students who satisfy all requirements to take CS-319, suppose you’ll have to pass too, i.e. grade available and is not F.
----------------------------------------------------
create or replace view Q14(id, name) 
as
--... SQL statements, possibly using other views/functions defined by you ...

ID    NAME
----- --------------------
00128 Zhang
12345 Shankar
45678 Levy
54321 Williams
76543 Brown
98765 Bourikas

----------------------------------------------------
-- Q15: Find departments that only hold courses in the same home building where the department office is located
----------------------------------------------------
create or replace view Q15(dept_name) 
as
--... SQL statements, possibly using other views/functions defined by you ...

DEPT_NAME      
--------- 
Elec. Eng.
History
Music
Physics

----------------------------------------------------
-- Q16: Find all students who have been taught by their advisors, include also section info. NOTE: USE A CORRELATED SUBQUERY
----------------------------------------------------
create or replace view Q16(student_id, student_name, advisor_id, advisor_name, course_id, sec_id, semester, year) 
as
--... SQL statements, possibly using other views/functions defined by you ...

STUDENT_ID STUDENT_NAME         ADVISOR_ID ADVISOR_NAME         COURSE_ID SEC_ID   SEMESTER       YEAR
---------- -------------------- ---------- -------------------- --------- -------- -------- ----------
12345      Shankar              10101      Srinivasan           CS-101    1        Fall           2017
12345      Shankar              10101      Srinivasan           CS-347    1        Fall           2017
12345      Shankar              10101      Srinivasan           CS-315    1        Spring         2018
44553      Peltier              22222      Einstein             PHY-101   1        Fall           2017
76653      Aoi                  98345      Kim                  EE-181    1        Spring         2017
98988      Tanaka               76766      Crick                BIO-101   1        Summer         2017
98988      Tanaka               76766      Crick                BIO-301   1        Summer         2018

----------------------------------------------------
-- Q17: Return all course id(s) of courses that are uniquely offered by one department, i.e. it is the only course offered by that department (NOTE: you are expected to use EXISTS) 
----------------------------------------------------
create or replace view Q17(course_id) 
as
--... SQL statements, possibly using other views/functions defined by you ...

COURSE_ID
---------
HIS-351
EE-181
FIN-201
MU-199
PHY-101


----------------------------------------------------
-- Q18: Find tilte of courses that have a prerequisite belonging to a different department than the course itself
----------------------------------------------------
create or replace view Q18(course_title, dept_name, prereq_course_title, prereq_dept_name) 
as
--... SQL statements, possibly using other views/functions defined by you ...

COURSE_TITLE            	DEPT_NAME	PREREQ_COURSE_TITLE	PREREQ_DEPT_NAME
---------------------------- 	-----------	----------------------	-----------
Intro. to Digital Systems	Elec. Eng.	Physical Principles	Physics



-- ##################################################
-- END OF QUIZ QUESTIONS, BEST OF LUCK
-- ##################################################
