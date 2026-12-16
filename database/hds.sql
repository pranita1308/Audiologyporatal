-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 16, 2026 at 07:30 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `hds`
--

-- --------------------------------------------------------

--
-- Table structure for table `admin_register`
--

CREATE TABLE `admin_register` (
  `id` int(11) NOT NULL,
  `name` varchar(15) NOT NULL,
  `email` varchar(40) NOT NULL,
  `password` varchar(15) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `appointment`
--

CREATE TABLE `appointment` (
  `id` int(11) NOT NULL,
  `first_name` varchar(20) NOT NULL,
  `middle_name` varchar(20) NOT NULL,
  `last_name` varchar(20) NOT NULL,
  `mothername` varchar(20) NOT NULL,
  `apt_date` date NOT NULL,
  `apt_time` varchar(15) NOT NULL,
  `age` int(11) NOT NULL,
  `mobno` int(11) NOT NULL,
  `email` varchar(40) NOT NULL,
  `score` int(11) NOT NULL,
  `message` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `contact`
--

CREATE TABLE `contact` (
  `id` int(5) NOT NULL,
  `fullname` varchar(20) NOT NULL,
  `email` varchar(30) NOT NULL,
  `mobno` varchar(10) NOT NULL,
  `address` varchar(30) NOT NULL,
  `message` varchar(30) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `doctor`
--

CREATE TABLE `doctor` (
  `id` int(4) NOT NULL,
  `fname` varchar(15) NOT NULL,
  `mname` varchar(15) NOT NULL,
  `lname` varchar(15) NOT NULL,
  `mobno` varchar(10) NOT NULL,
  `email` varchar(30) NOT NULL,
  `dob` date NOT NULL,
  `gender` varchar(10) NOT NULL,
  `aadhar` varchar(12) NOT NULL,
  `pan` varchar(15) NOT NULL,
  `maritalstatus` varchar(20) NOT NULL,
  `bloodgroup` varchar(10) NOT NULL,
  `doctorphoto` varchar(25) NOT NULL,
  `country` varchar(20) NOT NULL,
  `states` varchar(20) NOT NULL,
  `city` varchar(20) NOT NULL,
  `area` varchar(20) NOT NULL,
  `pincode` varchar(10) NOT NULL,
  `country1` varchar(10) NOT NULL,
  `states1` varchar(20) NOT NULL,
  `city1` varchar(20) NOT NULL,
  `area1` varchar(20) NOT NULL,
  `pincode1` varchar(10) NOT NULL,
  `education` varchar(30) NOT NULL,
  `specialisation` varchar(20) NOT NULL,
  `member` varchar(5) NOT NULL,
  `institute` varchar(30) NOT NULL,
  `educated` varchar(40) NOT NULL,
  `clinics` varchar(40) NOT NULL,
  `workbefore` varchar(40) NOT NULL,
  `surgeries` varchar(40) NOT NULL,
  `bnk_name` varchar(20) NOT NULL,
  `branch` varchar(15) NOT NULL,
  `acc_no` varchar(20) NOT NULL,
  `ifsc_code` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `doctorfeedback`
--

CREATE TABLE `doctorfeedback` (
  `id` int(11) NOT NULL,
  `patientname` varchar(20) NOT NULL,
  `datevisit` date NOT NULL,
  `doctorname` varchar(20) NOT NULL,
  `scheduling` varchar(15) NOT NULL,
  `waitingtime` varchar(15) NOT NULL,
  `explanation` int(15) NOT NULL,
  `attentiveness` int(15) NOT NULL,
  `treatment` varchar(15) NOT NULL,
  `treatmentplan` varchar(15) NOT NULL,
  `qualityofcare` varchar(15) NOT NULL,
  `cleanliness` varchar(15) NOT NULL,
  `staffbehaviour` varchar(15) NOT NULL,
  `recommendation` varchar(15) NOT NULL,
  `additionalnotes` varchar(30) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `doctor_register`
--

CREATE TABLE `doctor_register` (
  `id` int(15) NOT NULL,
  `name` varchar(20) NOT NULL,
  `email` varchar(30) NOT NULL,
  `password` varchar(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `employee`
--

CREATE TABLE `employee` (
  `id` int(11) NOT NULL,
  `firstname` varchar(15) NOT NULL,
  `middlename` varchar(15) NOT NULL,
  `lastname` varchar(15) NOT NULL,
  `mobno` varchar(14) NOT NULL,
  `alt_mobno` varchar(14) NOT NULL,
  `email` varchar(40) NOT NULL,
  `aadhar` varchar(12) NOT NULL,
  `dob` date NOT NULL,
  `pan_no` varchar(15) NOT NULL,
  `gender` varchar(7) NOT NULL,
  `maritual_status` varchar(10) NOT NULL,
  `institute_name` varchar(77) NOT NULL,
  `institute_city` varchar(20) NOT NULL,
  `university` varchar(50) NOT NULL,
  `course` varchar(20) NOT NULL,
  `passing_year` varchar(4) NOT NULL,
  `percentage` varchar(7) NOT NULL,
  `designation` varchar(30) NOT NULL,
  `work_exp` varchar(20) NOT NULL,
  `joindate` date NOT NULL,
  `password` varchar(20) NOT NULL,
  `country` varchar(20) NOT NULL,
  `state` varchar(20) NOT NULL,
  `city` varchar(20) NOT NULL,
  `area` varchar(30) NOT NULL,
  `bld_name` varchar(20) NOT NULL,
  `pincode` varchar(6) NOT NULL,
  `bnk_name` varchar(50) NOT NULL,
  `bnk_branch` varchar(20) NOT NULL,
  `acc_type` varchar(10) NOT NULL,
  `acc_no` varchar(20) NOT NULL,
  `ifs_code` varchar(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `leaveform`
--

CREATE TABLE `leaveform` (
  `id` int(10) NOT NULL,
  `fname` varchar(20) NOT NULL,
  `mname` varchar(20) NOT NULL,
  `lname` varchar(20) NOT NULL,
  `specialisation` varchar(20) NOT NULL,
  `department` varchar(20) NOT NULL,
  `doctorid` varchar(20) NOT NULL,
  `mobno` varchar(10) NOT NULL,
  `email` varchar(30) NOT NULL,
  `typeofleave` varchar(30) NOT NULL,
  `leavereason` varchar(40) NOT NULL,
  `numberdays` int(5) NOT NULL,
  `startdate` date NOT NULL,
  `endate` date NOT NULL,
  `coveringdoctor` varchar(20) NOT NULL,
  `mobile` int(10) NOT NULL,
  `emailid` varchar(30) NOT NULL,
  `specificnote` varchar(40) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `onlineappointment`
--

CREATE TABLE `onlineappointment` (
  `id` int(11) NOT NULL,
  `department` varchar(100) NOT NULL,
  `doctor` varchar(100) NOT NULL,
  `date` date NOT NULL,
  `time` time NOT NULL,
  `fullname` varchar(100) NOT NULL,
  `phone` varchar(15) NOT NULL,
  `message` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `patient`
--

CREATE TABLE `patient` (
  `id` int(11) NOT NULL,
  `firstname` varchar(15) NOT NULL,
  `middlename` varchar(15) NOT NULL,
  `lastname` varchar(15) NOT NULL,
  `mothername` varchar(15) NOT NULL,
  `gender` varchar(7) NOT NULL,
  `dob` date NOT NULL,
  `age` int(11) NOT NULL,
  `bld_grp` varchar(15) NOT NULL,
  `doct_refference` varchar(30) NOT NULL,
  `mobno` varchar(14) NOT NULL,
  `email` varchar(50) NOT NULL,
  `occuption` varchar(30) NOT NULL,
  `relation` varchar(10) NOT NULL,
  `password` varchar(20) NOT NULL,
  `country` varchar(20) NOT NULL,
  `state` varchar(40) NOT NULL,
  `city` varchar(20) NOT NULL,
  `area` varchar(30) NOT NULL,
  `bld_name` varchar(30) NOT NULL,
  `pincode` varchar(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `question`
--

CREATE TABLE `question` (
  `id` int(11) NOT NULL,
  `pat_age` varchar(2) NOT NULL,
  `ques` varchar(100) NOT NULL,
  `opt1` varchar(20) NOT NULL,
  `opt2` varchar(20) NOT NULL,
  `opt3` varchar(20) NOT NULL,
  `opt4` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `quiz_results`
--

CREATE TABLE `quiz_results` (
  `id` int(11) NOT NULL,
  `name` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `score` int(11) DEFAULT NULL,
  `total` int(11) DEFAULT NULL,
  `submitted_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `receipt`
--

CREATE TABLE `receipt` (
  `id` int(11) NOT NULL,
  `patientname` varchar(30) NOT NULL,
  `address` varchar(20) NOT NULL,
  `dateofbirth` date NOT NULL,
  `age` int(5) NOT NULL,
  `phonenumber` varchar(10) NOT NULL,
  `visitdate` date NOT NULL,
  `doctorname` varchar(20) NOT NULL,
  `appointmenttime` time(6) NOT NULL,
  `medicine` varchar(40) NOT NULL,
  `paymentmethod` varchar(15) NOT NULL,
  `amountpaid` varchar(15) NOT NULL,
  `transactionId` varchar(20) NOT NULL,
  `additionalnotes` varchar(40) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `test_result`
--

CREATE TABLE `test_result` (
  `id` int(11) NOT NULL,
  `Patient_name` varchar(40) NOT NULL,
  `score` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `user_register`
--

CREATE TABLE `user_register` (
  `id` int(11) NOT NULL,
  `name` varchar(15) NOT NULL,
  `email` varchar(40) NOT NULL,
  `password` varchar(15) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `admin_register`
--
ALTER TABLE `admin_register`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `appointment`
--
ALTER TABLE `appointment`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `contact`
--
ALTER TABLE `contact`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `doctor`
--
ALTER TABLE `doctor`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `doctorfeedback`
--
ALTER TABLE `doctorfeedback`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `doctor_register`
--
ALTER TABLE `doctor_register`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `employee`
--
ALTER TABLE `employee`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `leaveform`
--
ALTER TABLE `leaveform`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `onlineappointment`
--
ALTER TABLE `onlineappointment`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `patient`
--
ALTER TABLE `patient`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `question`
--
ALTER TABLE `question`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `quiz_results`
--
ALTER TABLE `quiz_results`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `receipt`
--
ALTER TABLE `receipt`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `user_register`
--
ALTER TABLE `user_register`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `admin_register`
--
ALTER TABLE `admin_register`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `appointment`
--
ALTER TABLE `appointment`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `contact`
--
ALTER TABLE `contact`
  MODIFY `id` int(5) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `doctor`
--
ALTER TABLE `doctor`
  MODIFY `id` int(4) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `doctorfeedback`
--
ALTER TABLE `doctorfeedback`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `doctor_register`
--
ALTER TABLE `doctor_register`
  MODIFY `id` int(15) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `employee`
--
ALTER TABLE `employee`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `leaveform`
--
ALTER TABLE `leaveform`
  MODIFY `id` int(10) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `onlineappointment`
--
ALTER TABLE `onlineappointment`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `patient`
--
ALTER TABLE `patient`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `question`
--
ALTER TABLE `question`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `quiz_results`
--
ALTER TABLE `quiz_results`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `receipt`
--
ALTER TABLE `receipt`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `user_register`
--
ALTER TABLE `user_register`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
