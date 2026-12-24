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
-- =====================================================================
-- Blood Donor Network - sample data (all names, phones and places are
-- fictional; coordinates are approximate points in and around Vellore).
-- Insert order respects foreign keys. Stock rows are OPENING balances;
-- the donation trigger then adds one unit per recorded donation.
-- =====================================================================
USE blood_donor_network;

INSERT INTO blood_bank (blood_bank_id, name, license_no, city, phone, email) VALUES
 (1, 'Vellore Central Blood Bank',    'BB-TN-0001', 'Vellore',   '+91 90000 10001', 'central@vcbb.example'),
 (2, 'Katpadi Regional Blood Centre', 'BB-TN-0002', 'Vellore',   '+91 90000 10002', 'info@katpadibc.example'),
 (3, 'Chennai Lifeline Blood Bank',   'BB-TN-0003', 'Chennai',   '+91 90000 10003', 'desk@lifeline.example'),
 (4, 'Bengaluru Red Cross Unit',      'BB-KA-0004', 'Bengaluru', '+91 90000 10004', 'unit@brcu.example'),
 (5, 'Tirupati Community Blood Bank', 'BB-AP-0005', 'Tirupati',  '+91 90000 10005', 'care@tcbb.example');

INSERT INTO hospital (hospital_id, name, registration_no, street, city, pincode, latitude, longitude, phone, approval_status, approved_by, approved_at) VALUES
 (1, 'Greenfield General Hospital',     'HOSP-1001', '12 Lake Road',        'Vellore', '632001', 12.920000, 79.130000, '+91 90000 20001', 'APPROVED', 1, '2026-11-02 10:00:00'),
 (2, 'Riverside Medical Centre',        'HOSP-1002', '4 Palar Street',      'Vellore', '632004', 12.935000, 79.150000, '+91 90000 20002', 'APPROVED', 1, '2026-11-05 11:30:00'),
 (3, 'St. Mary Care Hospital',          'HOSP-1003', '88 Station Road',     'Vellore', '632007', 12.970000, 79.140000, '+91 90000 20003', 'APPROVED', 2, '2026-11-09 09:15:00'),
 (4, 'Lakeview Children''s Hospital',   'HOSP-1004', '21 Anna Salai',       'Chennai', '600002', 13.082700, 80.270700, '+91 90000 20004', 'APPROVED', 3, '2026-11-12 15:45:00'),
 (5, 'Sunrise Multispeciality Hospital','HOSP-1005', '7 Gandhi Nagar',      'Vellore', '632006', 12.900000, 79.100000, '+91 90000 20005', 'PENDING',  NULL, NULL);

INSERT INTO donor (donor_id, full_name, date_of_birth, gender, email, blood_group, city, latitude, longitude, consent_given, consent_at, is_available, verification_status, verified_by, verified_at) VALUES
 (1, 'Aarav Mehta',   '1998-03-14', 'M', 'aarav.mehta@mail.example',   'A+', 'Vellore', 12.925000, 79.135000, 1, '2026-10-01 09:00:00', 1, 'VERIFIED', 1, '2026-10-02 10:00:00'),
 (2, 'Diya Nair',     '2000-07-22', 'F', 'diya.nair@mail.example',     'O-', 'Vellore', 12.930000, 79.120000, 1, '2026-10-03 12:20:00', 1, 'VERIFIED', 1, '2026-10-04 11:00:00'),
 (3, 'Rohan Iyer',    '1995-11-05', 'M', 'rohan.iyer@mail.example',    'B+', 'Vellore', 12.968000, 79.145000, 1, '2026-10-05 08:40:00', 1, 'VERIFIED', 2, '2026-10-06 09:30:00'),
 (4, 'Sneha Reddy',   '1999-01-30', 'F', 'sneha.reddy@mail.example',   'A+', 'Vellore', 12.915000, 79.150000, 1, '2026-10-07 17:10:00', 1, 'VERIFIED', 1, '2026-10-08 10:15:00'),
 (5, 'Karthik Raj',   '1992-09-09', 'M', 'karthik.raj@mail.example',   'O-', 'Chennai', 13.060000, 80.250000, 1, '2026-10-09 19:00:00', 0, 'VERIFIED', 3, '2026-10-10 12:00:00'),
 (6, 'Ishita Sharma', '2001-05-18', 'F', 'ishita.sharma@mail.example', 'B+', 'Vellore', 12.940000, 79.110000, 1, '2026-12-19 20:05:00', 1, 'PENDING',  NULL, NULL),
 (7, 'Vikram Singh',  '1994-12-02', 'M', 'vikram.singh@mail.example',  'A+', 'Vellore', 12.910000, 79.125000, 1, '2026-10-11 07:50:00', 1, 'VERIFIED', 1, '2026-10-12 09:00:00'),
 (8, 'Meera Pillai',  '1997-06-11', 'F', 'meera.pillai@mail.example',  'B+', 'Vellore', 12.975000, 79.135000, 1, '2026-10-13 14:30:00', 1, 'VERIFIED', 2, '2026-10-14 10:45:00');

INSERT INTO donor_phone (donor_id, phone) VALUES
 (1, '+91 98000 00001'), (1, '+91 98000 10001'),
 (2, '+91 98000 00002'),
 (3, '+91 98000 00003'),
 (4, '+91 98000 00004'),
 (5, '+91 98000 00005'),
 (6, '+91 98000 00006'),
 (7, '+91 98000 00007'),
 (8, '+91 98000 00008');

INSERT INTO blood_request (request_id, hospital_id, blood_group, units_needed, urgency, status, created_at, closed_at) VALUES
 (1, 1, 'A+', 2, 'CRITICAL', 'OPEN',   '2026-12-20 09:15:00', NULL),
 (2, 2, 'O-', 1, 'URGENT',   'OPEN',   '2026-12-21 14:40:00', NULL),
 (3, 3, 'B+', 3, 'URGENT',   'CLOSED', '2026-12-18 08:05:00', '2026-12-18 17:30:00'),
 (4, 1, 'O-', 2, 'CRITICAL', 'CLOSED', '2026-12-10 22:10:00', '2026-12-11 03:45:00'),
 (5, 4, 'B+', 1, 'PLANNED',  'OPEN',   '2026-12-22 11:00:00', NULL);

-- distance_km = great-circle distance donor <-> requesting hospital
INSERT INTO request_match (match_id, request_id, donor_id, distance_km, matched_at, response, responded_at) VALUES
 (1, 1, 1, 0.78, '2026-12-20 09:16:00', 'ACCEPTED', '2026-12-20 09:25:00'),
 (2, 1, 4, 2.24, '2026-12-20 09:16:00', 'PENDING',  NULL),
 (3, 1, 7, 1.24, '2026-12-20 09:16:00', 'DECLINED', '2026-12-20 09:40:00'),
 (4, 2, 2, 3.30, '2026-12-21 14:41:00', 'PENDING',  NULL),
 (5, 3, 3, 0.59, '2026-12-18 08:06:00', 'ACCEPTED', '2026-12-18 08:30:00'),
 (6, 3, 8, 0.78, '2026-12-18 08:06:00', 'ACCEPTED', '2026-12-18 08:50:00'),
 (7, 4, 2, 1.55, '2026-12-10 22:11:00', 'ACCEPTED', '2026-12-10 22:30:00');

INSERT INTO sms_alert (match_id, attempt_no, status, sent_at, delivered_at, provider_ref) VALUES
 (1, 1, 'DELIVERED', '2026-12-20 09:16:05', '2026-12-20 09:16:12', 'SMS-70001'),
 (2, 1, 'FAILED',    '2026-12-20 09:16:06', NULL,                  'SMS-70002'),
 (2, 2, 'DELIVERED', '2026-12-20 09:21:06', '2026-12-20 09:21:15', 'SMS-70009'),
 (3, 1, 'DELIVERED', '2026-12-20 09:16:07', '2026-12-20 09:16:20', 'SMS-70003'),
 (4, 1, 'SENT',      '2026-12-21 14:41:05', NULL,                  'SMS-70004'),
 (5, 1, 'DELIVERED', '2026-12-18 08:06:05', '2026-12-18 08:06:14', 'SMS-70005'),
 (6, 1, 'DELIVERED', '2026-12-18 08:06:06', '2026-12-18 08:06:18', 'SMS-70006'),
 (7, 1, 'DELIVERED', '2026-12-10 22:11:05', '2026-12-10 22:11:11', 'SMS-70007');

-- Opening stock (before the donations below are recorded)
INSERT INTO blood_stock (blood_bank_id, blood_group, units_available) VALUES
 (1, 'A+', 12), (1, 'O-', 3), (1, 'B+', 6),
 (2, 'B+', 9),  (2, 'A+', 4),
 (3, 'O-', 2),  (3, 'B+', 5),
 (4, 'O+', 20),
 (5, 'AB+', 7);

-- Each insert fires trg_donation_gap (90-day rule) and trg_donation_stock.
INSERT INTO donation (donation_id, donor_id, blood_bank_id, donated_on, volume_ml) VALUES
 (1, 1, 1, '2026-09-02', 350),
 (2, 2, 1, '2026-08-15', 350),
 (3, 3, 2, '2026-10-10', 350),
 (4, 5, 3, '2026-07-20', 350),
 (5, 7, 1, '2026-11-05', 350),
 (6, 2, 1, '2026-12-11', 350),
 (7, 8, 2, '2026-12-18', 350);
