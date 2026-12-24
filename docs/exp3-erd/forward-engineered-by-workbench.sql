-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema blood_donor_network
-- -----------------------------------------------------

-- -----------------------------------------------------
-- Schema blood_donor_network
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `blood_donor_network` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci ;
USE `blood_donor_network` ;

-- -----------------------------------------------------
-- Table `blood_donor_network`.`blood_bank`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `blood_donor_network`.`blood_bank` (
  `blood_bank_id` INT UNSIGNED NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(100) NOT NULL,
  `license_no` VARCHAR(30) NOT NULL,
  `city` VARCHAR(60) NOT NULL,
  `phone` VARCHAR(20) NOT NULL,
  `email` VARCHAR(100) NOT NULL,
  PRIMARY KEY (`blood_bank_id`),
  UNIQUE INDEX `uq_blood_bank_license` (`license_no` ASC) VISIBLE,
  UNIQUE INDEX `uq_blood_bank_email` (`email` ASC) VISIBLE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `blood_donor_network`.`hospital`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `blood_donor_network`.`hospital` (
  `hospital_id` INT UNSIGNED NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(120) NOT NULL,
  `registration_no` VARCHAR(30) NOT NULL,
  `street` VARCHAR(120) NOT NULL,
  `city` VARCHAR(60) NOT NULL,
  `pincode` CHAR(6) NOT NULL,
  `latitude` DECIMAL(9,6) NOT NULL,
  `longitude` DECIMAL(9,6) NOT NULL,
  `phone` VARCHAR(20) NOT NULL,
  `approval_status` ENUM('PENDING','APPROVED','REJECTED') NOT NULL DEFAULT 'PENDING',
  `approved_by` INT UNSIGNED NULL DEFAULT NULL,
  `approved_at` DATETIME NULL DEFAULT NULL,
  PRIMARY KEY (`hospital_id`),
  UNIQUE INDEX `uq_hospital_registration` (`registration_no` ASC) VISIBLE,
  INDEX `ix_hospital_approved_by` (`approved_by` ASC) VISIBLE,
  CONSTRAINT `fk_hospital_approved_by`
    FOREIGN KEY (`approved_by`)
    REFERENCES `blood_donor_network`.`blood_bank` (`blood_bank_id`)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `blood_donor_network`.`donor`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `blood_donor_network`.`donor` (
  `donor_id` INT UNSIGNED NOT NULL AUTO_INCREMENT,
  `full_name` VARCHAR(100) NOT NULL,
  `date_of_birth` DATE NOT NULL,
  `gender` ENUM('F','M','O') NOT NULL,
  `email` VARCHAR(100) NOT NULL,
  `blood_group` ENUM('A+','A-','B+','B-','AB+','AB-','O+','O-') NOT NULL,
  `city` VARCHAR(60) NOT NULL,
  `latitude` DECIMAL(9,6) NOT NULL,
  `longitude` DECIMAL(9,6) NOT NULL,
  `consent_given` TINYINT(1) NOT NULL,
  `consent_at` DATETIME NOT NULL,
  `is_available` TINYINT(1) NOT NULL DEFAULT 1,
  `verification_status` ENUM('PENDING','VERIFIED','REJECTED') NOT NULL DEFAULT 'PENDING',
  `verified_by` INT UNSIGNED NULL DEFAULT NULL,
  `verified_at` DATETIME NULL DEFAULT NULL,
  PRIMARY KEY (`donor_id`),
  UNIQUE INDEX `uq_donor_email` (`email` ASC) VISIBLE,
  INDEX `ix_donor_group_city` (`blood_group` ASC, `city` ASC) VISIBLE,
  INDEX `ix_donor_verified_by` (`verified_by` ASC) VISIBLE,
  CONSTRAINT `fk_donor_verified_by`
    FOREIGN KEY (`verified_by`)
    REFERENCES `blood_donor_network`.`blood_bank` (`blood_bank_id`)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `blood_donor_network`.`donor_phone`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `blood_donor_network`.`donor_phone` (
  `donor_id` INT UNSIGNED NOT NULL,
  `phone` VARCHAR(20) NOT NULL,
  PRIMARY KEY (`donor_id`, `phone`),
  CONSTRAINT `fk_donor_phone_donor`
    FOREIGN KEY (`donor_id`)
    REFERENCES `blood_donor_network`.`donor` (`donor_id`)
    ON DELETE CASCADE
    ON UPDATE CASCADE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `blood_donor_network`.`blood_request`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `blood_donor_network`.`blood_request` (
  `request_id` INT UNSIGNED NOT NULL AUTO_INCREMENT,
  `hospital_id` INT UNSIGNED NOT NULL,
  `blood_group` ENUM('A+','A-','B+','B-','AB+','AB-','O+','O-') NOT NULL,
  `units_needed` TINYINT UNSIGNED NOT NULL,
  `urgency` ENUM('CRITICAL','URGENT','PLANNED') NOT NULL DEFAULT 'URGENT',
  `status` ENUM('OPEN','CLOSED','CANCELLED') NOT NULL DEFAULT 'OPEN',
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `closed_at` DATETIME NULL DEFAULT NULL,
  PRIMARY KEY (`request_id`),
  INDEX `ix_request_hospital` (`hospital_id` ASC) VISIBLE,
  INDEX `ix_request_status_group` (`status` ASC, `blood_group` ASC) VISIBLE,
  CONSTRAINT `fk_request_hospital`
    FOREIGN KEY (`hospital_id`)
    REFERENCES `blood_donor_network`.`hospital` (`hospital_id`)
    ON DELETE RESTRICT
    ON UPDATE CASCADE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `blood_donor_network`.`request_match`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `blood_donor_network`.`request_match` (
  `match_id` INT UNSIGNED NOT NULL AUTO_INCREMENT,
  `request_id` INT UNSIGNED NOT NULL,
  `donor_id` INT UNSIGNED NOT NULL,
  `distance_km` DECIMAL(6,2) NOT NULL,
  `matched_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `response` ENUM('PENDING','ACCEPTED','DECLINED') NOT NULL DEFAULT 'PENDING',
  `responded_at` DATETIME NULL DEFAULT NULL,
  PRIMARY KEY (`match_id`),
  UNIQUE INDEX `uq_match_request_donor` (`request_id` ASC, `donor_id` ASC) VISIBLE,
  INDEX `ix_match_donor` (`donor_id` ASC) VISIBLE,
  CONSTRAINT `fk_match_request`
    FOREIGN KEY (`request_id`)
    REFERENCES `blood_donor_network`.`blood_request` (`request_id`)
    ON DELETE CASCADE
    ON UPDATE CASCADE,
  CONSTRAINT `fk_match_donor`
    FOREIGN KEY (`donor_id`)
    REFERENCES `blood_donor_network`.`donor` (`donor_id`)
    ON DELETE CASCADE
    ON UPDATE CASCADE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `blood_donor_network`.`sms_alert`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `blood_donor_network`.`sms_alert` (
  `match_id` INT UNSIGNED NOT NULL,
  `attempt_no` TINYINT UNSIGNED NOT NULL,
  `status` ENUM('QUEUED','SENT','DELIVERED','FAILED') NOT NULL DEFAULT 'QUEUED',
  `sent_at` DATETIME NOT NULL,
  `delivered_at` DATETIME NULL DEFAULT NULL,
  `provider_ref` VARCHAR(40) NULL DEFAULT NULL,
  PRIMARY KEY (`match_id`, `attempt_no`),
  CONSTRAINT `fk_sms_match`
    FOREIGN KEY (`match_id`)
    REFERENCES `blood_donor_network`.`request_match` (`match_id`)
    ON DELETE CASCADE
    ON UPDATE CASCADE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `blood_donor_network`.`donation`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `blood_donor_network`.`donation` (
  `donation_id` INT UNSIGNED NOT NULL AUTO_INCREMENT,
  `donor_id` INT UNSIGNED NOT NULL,
  `blood_bank_id` INT UNSIGNED NOT NULL,
  `donated_on` DATE NOT NULL,
  `volume_ml` SMALLINT UNSIGNED NOT NULL DEFAULT 350,
  PRIMARY KEY (`donation_id`),
  INDEX `ix_donation_donor_date` (`donor_id` ASC, `donated_on` ASC) VISIBLE,
  INDEX `ix_donation_bank` (`blood_bank_id` ASC) VISIBLE,
  CONSTRAINT `fk_donation_donor`
    FOREIGN KEY (`donor_id`)
    REFERENCES `blood_donor_network`.`donor` (`donor_id`)
    ON DELETE RESTRICT
    ON UPDATE CASCADE,
  CONSTRAINT `fk_donation_bank`
    FOREIGN KEY (`blood_bank_id`)
    REFERENCES `blood_donor_network`.`blood_bank` (`blood_bank_id`)
    ON DELETE RESTRICT
    ON UPDATE CASCADE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `blood_donor_network`.`blood_stock`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `blood_donor_network`.`blood_stock` (
  `blood_bank_id` INT UNSIGNED NOT NULL,
  `blood_group` ENUM('A+','A-','B+','B-','AB+','AB-','O+','O-') NOT NULL,
  `units_available` INT UNSIGNED NOT NULL DEFAULT 0,
  `last_updated` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`blood_bank_id`, `blood_group`),
  CONSTRAINT `fk_stock_bank`
    FOREIGN KEY (`blood_bank_id`)
    REFERENCES `blood_donor_network`.`blood_bank` (`blood_bank_id`)
    ON DELETE CASCADE
    ON UPDATE CASCADE)
ENGINE = InnoDB;

USE `blood_donor_network`;

DELIMITER $$
USE `blood_donor_network`$$
-- Rule: a donor cannot donate again within 90 days of the previous donation.
-- (90 days is the interval assumed for this project; make it configurable
--  if the blood bank's policy differs.)
CREATE TRIGGER trg_donation_gap
BEFORE INSERT ON donation
FOR EACH ROW
BEGIN
  IF EXISTS (SELECT 1 FROM donation
             WHERE donor_id = NEW.donor_id
               AND ABS(DATEDIFF(NEW.donated_on, donated_on)) < 90) THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Donor donated less than 90 days ago';
  END IF;
END$$

USE `blood_donor_network`$$
-- US11: recording a donation raises that bank's stock by one unit of the
-- donor's blood group (row is created if the bank has none yet).
CREATE TRIGGER trg_donation_stock
AFTER INSERT ON donation
FOR EACH ROW
BEGIN
  INSERT INTO blood_stock (blood_bank_id, blood_group, units_available)
  SELECT NEW.blood_bank_id, d.blood_group, 1
  FROM donor d WHERE d.donor_id = NEW.donor_id
  ON DUPLICATE KEY UPDATE units_available = units_available + 1;
END$$


DELIMITER ;

SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;
