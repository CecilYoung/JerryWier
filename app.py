import os
import psycopg2
from flask import Flask, request, jsonify, render_template_string, redirect, url_for
from datetime import datetime

app = Flask(__name__, static_folder='.', static_url_path='')

# Database connection
def get_db_connection():
    return psycopg2.connect(os.environ['DATABASE_URL'])

@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/blog.html')
def blog():
    return app.send_static_file('blog.html')

@app.route('/submit_contact', methods=['POST'])
def submit_contact():
    try:
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone', '')
        service = request.form.get('service', '')
        message = request.form.get('message', '')
        
        # Validate required fields
        if not name or not email:
            return jsonify({'success': False, 'error': 'Name and email are required'}), 400
        
        # Insert into database
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            """INSERT INTO contact_submissions (name, email, phone, service_needed, message) 
               VALUES (%s, %s, %s, %s, %s)""",
            (name, email, phone, service, message)
        )
        conn.commit()
        cur.close()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Thank you for your message! Jerry will get back to you soon.'})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/admin/submissions')
def admin_submissions():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            """SELECT id, name, email, phone, service_needed, message, submitted_at 
               FROM contact_submissions 
               ORDER BY submitted_at DESC"""
        )
        submissions = cur.fetchall()
        cur.close()
        conn.close()
        
        # HTML template for admin page
        admin_template = '''
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Contact Form Submissions - Admin</title>
            <link rel="stylesheet" href="/styles.css">
            <style>
                .admin-container { max-width: 1200px; margin: 2rem auto; padding: 0 1rem; }
                .submission-card { background: #FFF; border: 1px solid #E5E5E5; border-radius: 8px; padding: 1.5rem; margin-bottom: 1.5rem; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
                .submission-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; padding-bottom: 0.5rem; border-bottom: 1px solid #EEE; }
                .submission-meta { color: var(--muted-color); font-size: 0.9rem; }
                .service-badge { background: var(--primary-color); color: #FFF; padding: 0.25rem 0.75rem; border-radius: 15px; font-size: 0.8rem; text-transform: capitalize; }
                .contact-info { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin-bottom: 1rem; }
                .contact-item { background: var(--bg-light); padding: 0.75rem; border-radius: 4px; }
                .contact-item strong { color: var(--secondary-color); display: block; margin-bottom: 0.25rem; }
                .no-submissions { text-align: center; padding: 3rem; color: var(--muted-color); }
            </style>
        </head>
        <body style="padding-top: 0; background: var(--bg-light);">
            <div class="admin-container">
                <div style="background: #FFF; padding: 2rem; border-radius: 8px; margin-bottom: 2rem; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
                    <h1 style="font-family: var(--font-heading); color: var(--secondary-color); margin-bottom: 0.5rem;">Contact Form Submissions</h1>
                    <p style="color: var(--muted-color);">Total submissions: {{ total_count }}</p>
                    <a href="/" style="color: var(--primary-color); margin-top: 1rem; display: inline-block;">&larr; Back to Website</a>
                </div>
                
                {% if submissions %}
                    {% for submission in submissions %}
                    <div class="submission-card">
                        <div class="submission-header">
                            <h3 style="font-family: var(--font-heading); color: var(--secondary-color); margin: 0;">{{ submission[1] }}</h3>
                            <div style="display: flex; align-items: center; gap: 1rem;">
                                {% if submission[4] %}
                                <span class="service-badge">{{ submission[4] }}</span>
                                {% endif %}
                                <span class="submission-meta">#{{ submission[0] }} • {{ submission[6].strftime('%B %d, %Y at %I:%M %p') }}</span>
                            </div>
                        </div>
                        
                        <div class="contact-info">
                            <div class="contact-item">
                                <strong>Email</strong>
                                <a href="mailto:{{ submission[2] }}">{{ submission[2] }}</a>
                            </div>
                            {% if submission[3] %}
                            <div class="contact-item">
                                <strong>Phone</strong>
                                <a href="tel:{{ submission[3] }}">{{ submission[3] }}</a>
                            </div>
                            {% endif %}
                        </div>
                        
                        {% if submission[5] %}
                        <div style="margin-top: 1rem;">
                            <strong style="color: var(--secondary-color); display: block; margin-bottom: 0.5rem;">Message:</strong>
                            <div style="background: var(--bg-light); padding: 1rem; border-radius: 4px; white-space: pre-wrap;">{{ submission[5] }}</div>
                        </div>
                        {% endif %}
                    </div>
                    {% endfor %}
                {% else %}
                    <div class="no-submissions">
                        <div style="font-size: 3rem; margin-bottom: 1rem; opacity: 0.3;">📧</div>
                        <h3 style="font-family: var(--font-heading); margin-bottom: 1rem;">No submissions yet</h3>
                        <p>When visitors submit the contact form, their messages will appear here.</p>
                    </div>
                {% endif %}
            </div>
        </body>
        </html>
        '''
        
        return render_template_string(admin_template, submissions=submissions, total_count=len(submissions))
    
    except Exception as e:
        return f"Error loading submissions: {str(e)}", 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)