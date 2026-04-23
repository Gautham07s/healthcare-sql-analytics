
CREATE INDEX idx_doc_spec ON doctors(specialty_id);
CREATE INDEX idx_app_doc ON appointments(doctor_id);
CREATE INDEX idx_rev_doc ON reviews(doctor_id);
CREATE INDEX idx_app_date ON appointments(appointment_date);
