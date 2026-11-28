-- career_vault.sql
-- database for X10THINK CareerVault
-- just run this once, or let database.py create it automatically

CREATE DATABASE IF NOT EXISTS career_vault;
USE career_vault;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    password VARCHAR(50),
    full_name VARCHAR(100),
    email VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS profile (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    phone VARCHAR(20),
    address VARCHAR(200),
    dob VARCHAR(20),
    objective TEXT
);

CREATE TABLE IF NOT EXISTS resume (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    file_name VARCHAR(200),
    file_path VARCHAR(300),
    uploaded_on VARCHAR(30)
);

CREATE TABLE IF NOT EXISTS education (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    course VARCHAR(100),
    institute VARCHAR(150),
    year VARCHAR(10),
    percentage VARCHAR(10)
);

CREATE TABLE IF NOT EXISTS skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    skill_name VARCHAR(100),
    level VARCHAR(30)
);

CREATE TABLE IF NOT EXISTS certificates (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    cert_name VARCHAR(150),
    issued_by VARCHAR(150),
    year VARCHAR(10)
);

CREATE TABLE IF NOT EXISTS projects (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    title VARCHAR(150),
    description TEXT,
    tech_used VARCHAR(150)
);

CREATE TABLE IF NOT EXISTS applications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    company VARCHAR(150),
    role VARCHAR(100),
    status VARCHAR(50),
    applied_on VARCHAR(30)
);

CREATE TABLE IF NOT EXISTS interviews (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    company VARCHAR(150),
    round_name VARCHAR(100),
    interview_date VARCHAR(30),
    result VARCHAR(50)
);
