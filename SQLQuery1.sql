create database sql;
use sql;


CREATE TABLE students (
    Rollno INT PRIMARY KEY,
    Name VARCHAR(100),
    FatherName VARCHAR(100),
    Section VARCHAR(50),
    Gender VARCHAR(10),
    Contact VARCHAR(20),
    Address VARCHAR(255),
    BOD DATE
);

select * from students 