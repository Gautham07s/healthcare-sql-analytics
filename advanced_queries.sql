
-- Top 3 doctors per specialty
WITH ranked AS (
SELECT d.doctor_id,d.name,s.name AS specialty,AVG(r.rating) avg_rating,
RANK() OVER(PARTITION BY s.specialty_id ORDER BY AVG(r.rating) DESC) rnk
FROM doctors d
JOIN specialties s ON d.specialty_id=s.specialty_id
LEFT JOIN reviews r ON d.doctor_id=r.doctor_id
GROUP BY d.doctor_id)
SELECT * FROM ranked WHERE rnk<=3;

-- Doctor performance
SELECT d.name,COUNT(a.appointment_id) total_appointments,
AVG(r.rating) avg_rating,
(COUNT(a.appointment_id)*0.4 + AVG(r.rating)*0.6) performance_score
FROM doctors d
LEFT JOIN appointments a ON d.doctor_id=a.doctor_id
LEFT JOIN reviews r ON d.doctor_id=r.doctor_id
GROUP BY d.doctor_id
ORDER BY performance_score DESC;

-- Hospital performance
SELECT h.name,COUNT(a.appointment_id) total_appointments
FROM hospitals h
LEFT JOIN appointments a ON h.hospital_id=a.hospital_id
GROUP BY h.hospital_id
ORDER BY total_appointments DESC;

-- Patient frequency
SELECT p.name,COUNT(a.appointment_id) visits
FROM patients p
JOIN appointments a ON p.patient_id=a.patient_id
GROUP BY p.patient_id HAVING visits>1;

-- Dense rank
SELECT name,experience_years,
DENSE_RANK() OVER(ORDER BY experience_years DESC) exp_rank
FROM doctors;
