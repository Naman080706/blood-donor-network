USE blood_donor_network;

-- Q1 (required join query)
-- Question: for every OPEN request, which donors were matched, how far are
-- they from the hospital, and what did each answer?  (US06, US07, US08)
SELECT r.request_id, h.name AS hospital, r.blood_group, r.urgency,
       d.full_name AS donor, m.distance_km, m.response
FROM blood_request r
JOIN hospital h       ON h.hospital_id = r.hospital_id
JOIN request_match m  ON m.request_id  = r.request_id
JOIN donor d          ON d.donor_id    = m.donor_id
WHERE r.status = 'OPEN'
ORDER BY FIELD(r.urgency,'CRITICAL','URGENT','PLANNED'), r.request_id, m.distance_km;

-- Q2 (extra) units still unfilled for each OPEN request
SELECT r.request_id, h.name AS hospital, r.blood_group, r.units_needed,
       COALESCE(SUM(m.response = 'ACCEPTED'), 0) AS accepted,
       r.units_needed - COALESCE(SUM(m.response = 'ACCEPTED'), 0) AS still_needed
FROM blood_request r
JOIN hospital h            ON h.hospital_id = r.hospital_id
LEFT JOIN request_match m  ON m.request_id  = r.request_id
WHERE r.status = 'OPEN'
GROUP BY r.request_id, h.name, r.blood_group, r.units_needed
ORDER BY r.request_id;

-- Q3 (extra) stock after the sample donations were recorded
SELECT b.name AS blood_bank, s.blood_group, s.units_available
FROM blood_stock s JOIN blood_bank b ON b.blood_bank_id = s.blood_bank_id
ORDER BY b.blood_bank_id, s.blood_group;

-- Audit: sample matches must be verified donors of the SAME blood group (must return no rows).
-- (Cross-group compatibility rules, WBS 3.1.1, live in application code; the
--  sample data uses same-group matches only, so equality is a valid check here.)
SELECT m.match_id
FROM request_match m
JOIN blood_request r ON r.request_id = m.request_id
JOIN donor d         ON d.donor_id   = m.donor_id
WHERE d.blood_group <> r.blood_group
   OR d.verification_status <> 'VERIFIED';

-- Audit: stored distance vs distance recomputed by MySQL (difference > 0.05 km)
SELECT m.match_id, m.distance_km,
       ROUND(ST_Distance_Sphere(POINT(d.longitude, d.latitude),
                                POINT(h.longitude, h.latitude)) / 1000, 2) AS recomputed_km
FROM request_match m
JOIN blood_request r ON r.request_id = m.request_id
JOIN hospital h      ON h.hospital_id = r.hospital_id
JOIN donor d         ON d.donor_id   = m.donor_id
HAVING ABS(distance_km - recomputed_km) > 0.05;
