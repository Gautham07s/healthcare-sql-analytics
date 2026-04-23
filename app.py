from flask import Flask, render_template, request
from db_config import get_connection

app = Flask(__name__)

# 🔹 Utility function (cleaner & reusable)
def execute_query(query, params=None):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(query, params or ())
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result

# 🏠 Home
@app.route('/')
def home():
    return render_template('index.html')

# 👨‍⚕️ Doctors Listing
@app.route('/doctors')
def doctors():
    query = """
    SELECT d.name, s.name AS specialty, d.experience_years
    FROM doctors d
    JOIN specialties s ON d.specialty_id = s.specialty_id
    ORDER BY d.experience_years DESC;
    """
    data = execute_query(query)
    return render_template('doctors.html', doctors=data)

# 📊 Advanced Analytics (CTE + scoring)
@app.route('/analytics')
def analytics():
    query = """
    WITH performance AS (
        SELECT 
            d.doctor_id,
            d.name,
            s.name AS specialty,
            COUNT(a.appointment_id) AS total_appointments,
            COALESCE(AVG(r.rating), 0) AS avg_rating,
            (COUNT(a.appointment_id)*0.4 + COALESCE(AVG(r.rating),0)*0.6) AS score
        FROM doctors d
        JOIN specialties s ON d.specialty_id = s.specialty_id
        LEFT JOIN appointments a ON d.doctor_id = a.doctor_id
        LEFT JOIN reviews r ON d.doctor_id = r.doctor_id
        GROUP BY d.doctor_id
    )
    SELECT * FROM performance
    ORDER BY score DESC
    LIMIT 10;
    """
    data = execute_query(query)
    return render_template('analytics.html', data=data)

# 🥇 Top Doctors per Specialty (Window Function)
@app.route('/top-doctors')
def top_doctors():
    query = """
    WITH ranked AS (
        SELECT 
            d.name,
            s.name AS specialty,
            AVG(r.rating) AS rating,
            RANK() OVER (
                PARTITION BY s.specialty_id 
                ORDER BY AVG(r.rating) DESC
            ) AS rank_pos
        FROM doctors d
        JOIN specialties s ON d.specialty_id = s.specialty_id
        LEFT JOIN reviews r ON d.doctor_id = r.doctor_id
        GROUP BY d.doctor_id
    )
    SELECT * FROM ranked
    WHERE rank_pos <= 3;
    """
    data = execute_query(query)
    return render_template('top_doctors.html', data=data)

# 🧪 SQL Query Executor (HIGH IMPACT FEATURE)
@app.route('/query', methods=['GET', 'POST'])
def query_executor():
    result = None
    error = None

    if request.method == 'POST':
        sql_query = request.form['query']

        try:
            result = execute_query(sql_query)
        except Exception as e:
            error = str(e)

    return render_template('query.html', result=result, error=error)

# 🚀 Run App
if __name__ == '__main__':
    app.run(debug=True)