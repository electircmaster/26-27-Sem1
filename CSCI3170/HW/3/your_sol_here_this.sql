--SID: 
--NAME:

-- ##################################################
-- START OF ASSIGNMENT 3 QUESTIONS
-- SAVE YOUR WORK FREQUENTY
-- ##################################################
-- once complete you may easily run your code as follows
-- e.g., select * from Q1; 
-- ##################################################
-- feel free to add comments/ assumptions/ explainations if your answers dont match exactly
-- ##################################################


----------------------------------------------------
-- Q1: Find a list of all unique grades recorded in the database, order in asc. [DONE FOR YOU]
----------------------------------------------------
create or replace view Q1(grade)
as
select distinct grade from takes order by grade asc;


----------------------------------------------------
-- Q2: Find students who do not have/ haven't been assigned an advisor
----------------------------------------------------
create or replace view Q2(id, name)
as
--... SQL statements, possibly using other views/functions defined by you ...


----------------------------------------------------
--Q3: Find the names of all instructors in the Comp. Sci. department who have taught some course and the course_id.
----------------------------------------------------
create or replace view Q3(name, course_id)
as
--... SQL statements, possibly using other views/functions defined by you ...


----------------------------------------------------
--Q4: Find courses that ran in Fall 2017 and in Spring 2018 (Do this using INTERSECT)
----------------------------------------------------
create or replace view Q4(course_id)
as
--... SQL statements, possibly using other views/functions defined by you ...


----------------------------------------------------
--Q5: Find the number of students enrolling in each section offered in Fall 2017.
----------------------------------------------------
create or replace view Q5(course_id, sec_id, enrolments)
as
--... SQL statements, possibly using other views/functions defined by you ...



----------------------------------------------------
--Q6: Display the name of all students who have never taken a course. (DO THIS WITH A SUBQUERY)
----------------------------------------------------
create or replace view Q6(name)
as
--... SQL statements, possibly using other views/functions defined by you ...



----------------------------------------------------
-- Q7: Find a list of ID and name of each student who has taken at least one Comp. Sci. course 
----------------------------------------------------
create or replace view Q7(id, name)
as
--... SQL statements, possibly using other views/functions defined by you ...


----------------------------------------------------
-- Q8: Find number of instructors with the university wide global highest salary
----------------------------------------------------
create or replace view Q8(num_instructor_max_sal)
as
--... SQL statements, possibly using other views/functions defined by you ...



-- ##################################################
-- end of easy questions, keep going
-- ##################################################


----------------------------------------------------
-- Q9: Find departments where the average instructor salary is higher than the overall university average salary.
----------------------------------------------------
create or replace view Q9(dept_name, avg_dept_salary) 
as
--... SQL statements, possibly using other views/functions defined by you ...


----------------------------------------------------
-- Q10: Identify the department(s) with the maximum budget and the department(s) with the minimum budget. Perform this without using the MAX(), MIN(), ORDER BY, or LIMIT clauses.
----------------------------------------------------
create or replace view Q10(dept_name, budget) 
as
--... SQL statements, possibly using other views/functions defined by you ...


----------------------------------------------------
-- Q11: Find students who have taken all the courses offered by his/her department
----------------------------------------------------
create or replace view Q11(ID, name, dept_name) 
as
--... SQL statements, possibly using other views/functions defined by you ...


----------------------------------------------------
-- Q12: Find the pairs (a,b) of timeslots that overlap; let time_slot_id_a be smaller than time_slot_id_b
----------------------------------------------------
create or replace view Q12(time_slot_id_a, time_slot_id_b) 
as
--... SQL statements, possibly using other views/functions defined by you ...


----------------------------------------------------
-- Q13: Assuming there is no single room available, find me pairs of rooms that I should book to accommodate 511 students.
----------------------------------------------------
create or replace view Q13(building1, room_number1, capacity1, building2, room_number2, capacity2, total_capacity)
as
--... SQL statements, possibly using other views/functions defined by you ...


----------------------------------------------------
-- Q14: Find students who satisfy all requirements to take CS-319, suppose you’ll have to pass too, i.e. grade available and is not F.
----------------------------------------------------
create or replace view Q14(id, name) 
as
--... SQL statements, possibly using other views/functions defined by you ...


----------------------------------------------------
-- Q15: Find departments that only hold courses in the same home building where the department office is located
----------------------------------------------------
create or replace view Q15(dept_name) 
as
--... SQL statements, possibly using other views/functions defined by you ...


----------------------------------------------------
-- Q16: Find all students who have been taught by their advisors, include also section info. NOTE: USE A CORRELATED SUBQUERY
----------------------------------------------------
create or replace view Q16(student_id, student_name, advisor_id, advisor_name, course_id, sec_id, semester, year) 
as
--... SQL statements, possibly using other views/functions defined by you ...


----------------------------------------------------
-- Q17: Return all course id(s) of courses that are uniquely offered by one department, i.e. it is the only course offered by that department (NOTE: you are expected to use EXISTS) 
----------------------------------------------------
create or replace view Q17(course_id) 
as
--... SQL statements, possibly using other views/functions defined by you ...


----------------------------------------------------
-- Q18: Find title of courses that have a prerequisite belonging to a different department than the course itself
----------------------------------------------------
create or replace view Q18(course_title, dept_name, prereq_course_title, prereq_dept_name) 
as
--... SQL statements, possibly using other views/functions defined by you ...


----------------------------------------------------
-- Q19: Grades are mapped to a grade point as follows: A:10, B:8, C:6, D:4 and F:0. We provide a table to store these mappings. Write a query to find the CPI of each student (Formula: Multiply each course's grade point by its credit value (or units), sum those weighted points across all courses taken, and divide by the total credits). Make sure students who have not got a non-null grade in any course are displayed with a CPI of null.
----------------------------------------------------

CREATE TABLE grade_mappings (
    grade CHAR(1) PRIMARY KEY,
    grade_point INT NOT NULL
);

INSERT INTO grade_mappings (grade, grade_point) VALUES
    ('A', 10),
    ('B', 8),
    ('C', 6),
    ('D', 4),
    ('F', 0);

create or replace view Q19(student_id, cpi) 
as
--... SQL statements, possibly using other views/functions defined by you ...


-- ##################################################
-- END OF ASS 3 QUESTIONS, BEST OF LUCK
-- ##################################################
