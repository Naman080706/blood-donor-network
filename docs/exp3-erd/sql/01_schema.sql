-- =====================================================================
-- Blood Donor Network - MySQL 8 schema (3NF)
-- BCSE301P Software Engineering Lab - Experiment 3 (ER modelling)
-- Naman Jain - 24BKT0140
-- Run in MySQL Workbench (File > Open SQL Script > Execute) or:
--   mysql -u root -p < 01_schema.sql
-- =====================================================================
DROP DATABASE IF EXISTS blood_donor_network;
CREATE DATABASE blood_donor_network
  CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE blood_donor_network;

-- ---------- BLOOD_BANK -------------------------------------------------
CREATE TABLE blood_bank (
  blood_bank_id  INT UNSIGNED NOT NULL AUTO_INCREMENT,
  name           VARCHAR(100) NOT NULL,
  license_no     VARCHAR(30)  NOT NULL,
  city           VARCHAR(60)  NOT NULL,
  phone          VARCHAR(20)  NOT NULL,
  email          VARCHAR(100) NOT NULL,
  PRIMARY KEY (blood_bank_id),
  UNIQUE KEY uq_blood_bank_license (license_no),
  UNIQUE KEY uq_blood_bank_email (email)
) ENGINE=InnoDB;

-- ---------- HOSPITAL ---------------------------------------------------
-- US04: a blood bank approves hospital accounts.
-- (approved_by uses ON UPDATE RESTRICT: MySQL forbids a CHECK on a column
--  whose foreign key cascades updates.)
CREATE TABLE hospital (
  hospital_id      INT UNSIGNED NOT NULL AUTO_INCREMENT,
  name             VARCHAR(120) NOT NULL,
  registration_no  VARCHAR(30)  NOT NULL,
  street           VARCHAR(120) NOT NULL,          -- composite address:
  city             VARCHAR(60)  NOT NULL,          --   street + city + pincode
  pincode          CHAR(6)      NOT NULL,
  latitude         DECIMAL(9,6) NOT NULL,
  longitude        DECIMAL(9,6) NOT NULL,
  phone            VARCHAR(20)  NOT NULL,
  approval_status  ENUM('PENDING','APPROVED','REJECTED') NOT NULL DEFAULT 'PENDING',
  approved_by      INT UNSIGNED NULL,
  approved_at      DATETIME     NULL,
  PRIMARY KEY (hospital_id),
  UNIQUE KEY uq_hospital_registration (registration_no),
  KEY ix_hospital_approved_by (approved_by),
  CONSTRAINT fk_hospital_approved_by FOREIGN KEY (approved_by)
    REFERENCES blood_bank (blood_bank_id) ON UPDATE RESTRICT ON DELETE RESTRICT,
  CONSTRAINT ck_hospital_approval CHECK (
    approval_status <> 'APPROVED' OR (approved_by IS NOT NULL AND approved_at IS NOT NULL))
) ENGINE=InnoDB;

-- ---------- DONOR ------------------------------------------------------
-- US01 register with consent, US02 availability, US03 verification.
-- Age is a DERIVED attribute (from date_of_birth) and is not stored.
CREATE TABLE donor (
  donor_id            INT UNSIGNED NOT NULL AUTO_INCREMENT,
  full_name           VARCHAR(100) NOT NULL,
  date_of_birth       DATE         NOT NULL,
  gender              ENUM('F','M','O') NOT NULL,
  email               VARCHAR(100) NOT NULL,
  blood_group         ENUM('A+','A-','B+','B-','AB+','AB-','O+','O-') NOT NULL,
  city                VARCHAR(60)  NOT NULL,
  latitude            DECIMAL(9,6) NOT NULL,
  longitude           DECIMAL(9,6) NOT NULL,
  consent_given       TINYINT(1)   NOT NULL,
  consent_at          DATETIME     NOT NULL,
  is_available        TINYINT(1)   NOT NULL DEFAULT 1,
  verification_status ENUM('PENDING','VERIFIED','REJECTED') NOT NULL DEFAULT 'PENDING',
  verified_by         INT UNSIGNED NULL,
  verified_at         DATETIME     NULL,
  PRIMARY KEY (donor_id),
  UNIQUE KEY uq_donor_email (email),
  KEY ix_donor_group_city (blood_group, city),
  KEY ix_donor_verified_by (verified_by),
  CONSTRAINT fk_donor_verified_by FOREIGN KEY (verified_by)
    REFERENCES blood_bank (blood_bank_id) ON UPDATE RESTRICT ON DELETE RESTRICT,
  CONSTRAINT ck_donor_consent CHECK (consent_given = 1),
  CONSTRAINT ck_donor_verification CHECK (
    verification_status <> 'VERIFIED' OR (verified_by IS NOT NULL AND verified_at IS NOT NULL))
) ENGINE=InnoDB;

-- ---------- DONOR_PHONE (multivalued attribute of DONOR) --------------
CREATE TABLE donor_phone (
  donor_id  INT UNSIGNED NOT NULL,
  phone     VARCHAR(20)  NOT NULL,
  PRIMARY KEY (donor_id, phone),
  CONSTRAINT fk_donor_phone_donor FOREIGN KEY (donor_id)
    REFERENCES donor (donor_id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB;

-- ---------- BLOOD_REQUEST ---------------------------------------------
-- US05 raise urgent request, US10 close request.
CREATE TABLE blood_request (
  request_id    INT UNSIGNED NOT NULL AUTO_INCREMENT,
  hospital_id   INT UNSIGNED NOT NULL,
  blood_group   ENUM('A+','A-','B+','B-','AB+','AB-','O+','O-') NOT NULL,
  units_needed  TINYINT UNSIGNED NOT NULL,
  urgency       ENUM('CRITICAL','URGENT','PLANNED') NOT NULL DEFAULT 'URGENT',
  status        ENUM('OPEN','CLOSED','CANCELLED') NOT NULL DEFAULT 'OPEN',
  created_at    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  closed_at     DATETIME NULL,
  PRIMARY KEY (request_id),
  KEY ix_request_hospital (hospital_id),
  KEY ix_request_status_group (status, blood_group),
  CONSTRAINT fk_request_hospital FOREIGN KEY (hospital_id)
    REFERENCES hospital (hospital_id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT ck_request_units CHECK (units_needed > 0),
  CONSTRAINT ck_request_closed CHECK (
    (status = 'OPEN' AND closed_at IS NULL) OR (status <> 'OPEN' AND closed_at IS NOT NULL))
) ENGINE=InnoDB;

-- ---------- REQUEST_MATCH (associative entity, M:N DONOR - REQUEST) ----
-- US06 matching, US07 accept/decline, US08 hospital tracks responses.
-- Business rule: a donor is matched to a given request at most once.
CREATE TABLE request_match (
  match_id      INT UNSIGNED NOT NULL AUTO_INCREMENT,
  request_id    INT UNSIGNED NOT NULL,
  donor_id      INT UNSIGNED NOT NULL,
  distance_km   DECIMAL(6,2) NOT NULL,
  matched_at    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  response      ENUM('PENDING','ACCEPTED','DECLINED') NOT NULL DEFAULT 'PENDING',
  responded_at  DATETIME NULL,
  PRIMARY KEY (match_id),
  UNIQUE KEY uq_match_request_donor (request_id, donor_id),
  KEY ix_match_donor (donor_id),
  CONSTRAINT fk_match_request FOREIGN KEY (request_id)
    REFERENCES blood_request (request_id) ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT fk_match_donor FOREIGN KEY (donor_id)
    REFERENCES donor (donor_id) ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT ck_match_distance CHECK (distance_km >= 0),
  CONSTRAINT ck_match_response CHECK (
    (response = 'PENDING' AND responded_at IS NULL) OR (response <> 'PENDING' AND responded_at IS NOT NULL))
) ENGINE=InnoDB;

-- ---------- SMS_ALERT (weak entity of REQUEST_MATCH) -------------------
-- US09 delivery status; one row per sending attempt.
-- Identified by (match_id, attempt_no): attempt_no is the partial key.
CREATE TABLE sms_alert (
  match_id      INT UNSIGNED NOT NULL,
  attempt_no    TINYINT UNSIGNED NOT NULL,
  status        ENUM('QUEUED','SENT','DELIVERED','FAILED') NOT NULL DEFAULT 'QUEUED',
  sent_at       DATETIME NOT NULL,
  delivered_at  DATETIME NULL,
  provider_ref  VARCHAR(40) NULL,
  PRIMARY KEY (match_id, attempt_no),
  CONSTRAINT fk_sms_match FOREIGN KEY (match_id)
    REFERENCES request_match (match_id) ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT ck_sms_attempt CHECK (attempt_no BETWEEN 1 AND 3),
  CONSTRAINT ck_sms_delivered CHECK (
    (status = 'DELIVERED' AND delivered_at IS NOT NULL) OR (status <> 'DELIVERED' AND delivered_at IS NULL))
) ENGINE=InnoDB;

-- ---------- DONATION ---------------------------------------------------
-- US11 record donation, US12 donor views history.
CREATE TABLE donation (
  donation_id    INT UNSIGNED NOT NULL AUTO_INCREMENT,
  donor_id       INT UNSIGNED NOT NULL,
  blood_bank_id  INT UNSIGNED NOT NULL,
  donated_on     DATE NOT NULL,
  volume_ml      SMALLINT UNSIGNED NOT NULL DEFAULT 350,
  PRIMARY KEY (donation_id),
  KEY ix_donation_donor_date (donor_id, donated_on),
  KEY ix_donation_bank (blood_bank_id),
  CONSTRAINT fk_donation_donor FOREIGN KEY (donor_id)
    REFERENCES donor (donor_id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_donation_bank FOREIGN KEY (blood_bank_id)
    REFERENCES blood_bank (blood_bank_id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT ck_donation_volume CHECK (volume_ml BETWEEN 100 AND 500)
) ENGINE=InnoDB;

-- ---------- BLOOD_STOCK (weak entity of BLOOD_BANK) --------------------
-- Identified by (blood_bank_id, blood_group): one row per bank per group.
CREATE TABLE blood_stock (
  blood_bank_id    INT UNSIGNED NOT NULL,
  blood_group      ENUM('A+','A-','B+','B-','AB+','AB-','O+','O-') NOT NULL,
  units_available  INT UNSIGNED NOT NULL DEFAULT 0,
  last_updated     TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (blood_bank_id, blood_group),
  CONSTRAINT fk_stock_bank FOREIGN KEY (blood_bank_id)
    REFERENCES blood_bank (blood_bank_id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB;

-- ---------- Business-rule triggers ------------------------------------
DELIMITER $$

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
