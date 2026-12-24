-- Each statement below is EXPECTED TO FAIL. Run with: mysql --force
USE blood_donor_network;
SELECT 'T1 duplicate match (same donor, same request)' AS test;
INSERT INTO request_match (request_id, donor_id, distance_km) VALUES (1, 1, 0.78);
SELECT 'T2 donation 69 days after the previous one' AS test;
INSERT INTO donation (donor_id, blood_bank_id, donated_on) VALUES (3, 2, '2026-12-18');
SELECT 'T3 donor registered without consent' AS test;
INSERT INTO donor (full_name, date_of_birth, gender, email, blood_group, city, latitude, longitude, consent_given, consent_at)
VALUES ('No Consent', '2000-01-01', 'O', 'noconsent@mail.example', 'O+', 'Vellore', 12.9, 79.1, 0, NOW());
SELECT 'T4 request for a hospital that does not exist' AS test;
INSERT INTO blood_request (hospital_id, blood_group, units_needed) VALUES (99, 'A+', 1);
SELECT 'T5 hospital marked APPROVED with no approving blood bank' AS test;
UPDATE hospital SET approval_status = 'APPROVED' WHERE hospital_id = 5;
SELECT 'T6 open request carrying a closed_at time' AS test;
INSERT INTO blood_request (hospital_id, blood_group, units_needed, status, closed_at) VALUES (1, 'A+', 1, 'OPEN', NOW());
SELECT 'T7 fourth SMS attempt' AS test;
INSERT INTO sms_alert (match_id, attempt_no, status, sent_at) VALUES (2, 4, 'QUEUED', NOW());
