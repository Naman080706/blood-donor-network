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
