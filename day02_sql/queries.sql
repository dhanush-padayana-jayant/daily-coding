-- Day 2 - SQL: joins, aggregation, window functions (SQLite syntax).

CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT, dept TEXT);
CREATE TABLE scores   (student_id INTEGER, subject TEXT, marks INTEGER);

INSERT INTO students VALUES (1,'Asha','ECE'),(2,'Ravi','CSE'),(3,'Meera','ECE'),(4,'Kiran','CSE'),(5,'Zoya','CSE');
INSERT INTO scores VALUES
 (1,'Maths',82),(1,'Physics',74),
 (2,'Maths',91),(2,'Physics',88),
 (3,'Maths',67),(3,'Physics',79),
 (4,'Maths',55),(4,'Physics',61);

-- Q1: average marks per student (students with no scores are kept)
SELECT s.name, ROUND(AVG(sc.marks), 1) AS avg_marks
FROM students s LEFT JOIN scores sc ON sc.student_id = s.id
GROUP BY s.id ORDER BY avg_marks DESC, s.name;

-- Q2: departments whose average is above 75
SELECT s.dept, ROUND(AVG(sc.marks), 1) AS dept_avg
FROM students s JOIN scores sc ON sc.student_id = s.id
GROUP BY s.dept HAVING AVG(sc.marks) > 75;

-- Q3: rank students inside each department by total marks
SELECT dept, name, total,
       RANK() OVER (PARTITION BY dept ORDER BY total DESC) AS dept_rank
FROM (SELECT s.dept, s.name, SUM(sc.marks) AS total
      FROM students s JOIN scores sc ON sc.student_id = s.id
      GROUP BY s.id)
ORDER BY dept, dept_rank;
