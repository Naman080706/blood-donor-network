-- =====================================================================
-- Run this AFTER Workbench Forward Engineer.
-- MySQL Workbench 8.0 has no place for CHECK constraints in its model, so the
-- generated schema loses them. This script adds the 10 CHECKs back (identical
-- text to 01_schema.sql), which restores the business rules tested in 04_rule_tests.sql.
-- =====================================================================
USE blood_donor_network;

ALTER TABLE hospital
  ADD CONSTRAINT ck_hospital_approval CHECK ( approval_status <> 'APPROVED' OR (approved_by IS NOT NULL AND approved_at IS NOT NULL));

ALTER TABLE donor
  ADD CONSTRAINT ck_donor_consent CHECK (consent_given = 1);

ALTER TABLE donor
  ADD CONSTRAINT ck_donor_verification CHECK ( verification_status <> 'VERIFIED' OR (verified_by IS NOT NULL AND verified_at IS NOT NULL));

ALTER TABLE blood_request
  ADD CONSTRAINT ck_request_units CHECK (units_needed > 0);

ALTER TABLE blood_request
  ADD CONSTRAINT ck_request_closed CHECK ( (status = 'OPEN' AND closed_at IS NULL) OR (status <> 'OPEN' AND closed_at IS NOT NULL));

ALTER TABLE request_match
  ADD CONSTRAINT ck_match_distance CHECK (distance_km >= 0);

ALTER TABLE request_match
  ADD CONSTRAINT ck_match_response CHECK ( (response = 'PENDING' AND responded_at IS NULL) OR (response <> 'PENDING' AND responded_at IS NOT NULL));

ALTER TABLE sms_alert
  ADD CONSTRAINT ck_sms_attempt CHECK (attempt_no BETWEEN 1 AND 3);

ALTER TABLE sms_alert
  ADD CONSTRAINT ck_sms_delivered CHECK ( (status = 'DELIVERED' AND delivered_at IS NOT NULL) OR (status <> 'DELIVERED' AND delivered_at IS NULL));

ALTER TABLE donation
  ADD CONSTRAINT ck_donation_volume CHECK (volume_ml BETWEEN 100 AND 500);
