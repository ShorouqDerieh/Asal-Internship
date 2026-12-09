CREATE TABLE Trainees(
trainee_id int AUTO_INCREMENT primary key,
full_name varchar(255) not null,
email varchar(255) unique,
phone varchar(15),
registration_date date default(current_date())
);

CREATE TABLE Trainers(
trainer_id int AUTO_INCREMENT primary key,
full_name varchar(255) not null,
email varchar(255) unique,
specialization varchar(200)
);

CREATE TABLE courses(
course_id int AUTO_INCREMENT primary key,
course_name varchar(255) not null,
trainer_id int not null,
duration int,
foreign key (trainer_id) references trainers (trainer_id),
check (duration>0)
);

CREATE TABLE enrollments(
enrollment_id INT AUTO_INCREMENT primary key,
course_id int not null,
trainee_id int not null, 
enrollment_date date default(current_date()),
grade int, 
foreign key (trainee_id) references trainees (trainee_id),
foreign key (course_id) references courses (course_id), 
check (grade BETWEEN 0 AND 100)
);

INSERT INTO trainees (full_name, email, phone)
VALUES ('Shihnaz Nasser', 'shihnaz@asal.tech', '+970568932214'),
('Ahmad Ali','ahmad@asal.tech','+972581453621'),
('Hala Ahmad','hala@asal.tech','+970599621302'),
('Ayman Ali','ayman@asal.tech','+970599133063'),
('Eman Mahmoud','eman@asal.tech','+972568139259');

INSERT INTO trainers (full_name, email, specialization)
VALUES ('Shorouq Derieh','shorouq@gmail.com','C++ Programming'),
('Hiba Burhan','hiba@gmail.com','Database Systems'),
('Omar Ahmad','omar@gmail.com','Computer Networks');

INSERT INTO courses (course_name,trainer_id,duration)
VALUES ('C++ Fundamentals',1,40),
('Advanced C++',1,50),
('SQL & Database Design',2,35),
('Computer Networks Basics',3,30);

INSERT INTO enrollments (course_id,trainee_id,grade)
VALUES (1,1,95),
(1,2,88),
(1,3,92),
(2,4,85),
(3,1,98),
(3,2,87);

SELECT t.full_name FROM enrollments as e
INNER JOIN trainees as t
ON e.trainee_id=t.trainee_id
WHERE course_id=1;

SELECT c.course_name,t.full_name FROM courses as c
INNER jOIN trainers as t
ON c.trainer_id=t.trainer_id;

SELECT c.course_name, COUNT(e.enrollment_id) AS trainee_count
FROM courses AS c
LEFT JOIN enrollments AS e
ON c.course_id = e.course_id
GROUP BY c.course_id;

SELECT c.course_name, COUNT(e.enrollment_id) AS trainee_count
FROM courses AS c
LEFT JOIN enrollments AS e
ON c.course_id = e.course_id
GROUP BY c.course_id
HAVING trainee_count >2;

SELECT t.full_name
FROM trainees AS t
LEFT JOIN enrollments AS e
    ON t.trainee_id = e.trainee_id
WHERE enrollment_id IS NULL;

SELECT c.course_name,t.full_name,e.grade FROM enrollments AS e 
INNER JOIN trainees AS t
ON t.trainee_id=e.trainee_id
INNER JOIN courses as c
ON c.course_id=e.course_id
WHERE e.grade = (
    SELECT MAX(e2.grade)
    FROM enrollments AS e2
    WHERE e2.course_id = e.course_id
);

UPDATE trainees SET email='ahmad.new@example.com' where trainee_id=2;

DELETE FROM enrollments WHERE enrollment_id=4;

SHOW INDEX FROM enrollments;

START TRANSACTION;
INSERT INTO enrollments (course_id,trainee_id,grade)
VALUES (4,5,99);

SELECT *
FROM enrollments
WHERE course_id = 4 AND trainee_id = 5;

ROLLBACK;

SELECT *
FROM enrollments
WHERE course_id = 4 AND trainee_id = 5;

START TRANSACTION;
INSERT INTO enrollments (course_id,trainee_id,grade)
VALUES (4,5,99);

COMMIT;

SELECT *
FROM enrollments
WHERE course_id = 4 AND trainee_id = 5;
