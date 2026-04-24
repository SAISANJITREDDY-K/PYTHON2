from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder='.', static_url_path='')

@app.route('/')
def home():
    return app.send_static_file('index.html')

@app.route('/<path:path>')
def static_proxy(path):
    # Serve any static file from the project root
    return send_from_directory('.', path)

@app.route('/api/submit-assessment', methods=['POST'])
def submit_assessment():
    # Support both JSON and form-encoded submission
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict(flat=True)

    # Example career matching logic
    name = data.get('name', 'Student')
    education = data.get('education', '')
    interests = data.get('interests', '')
    skills = data.get('skills', '')

    matches = [
        {
            'title': 'Full-Stack Developer',
            'fit': 92,
            'summary': 'Build end-to-end web applications using both front-end and back-end technologies.',
        },
        {
            'title': 'UX/UI Designer',
            'fit': 85,
            'summary': 'Design intuitive user experiences and attractive interfaces for digital products.',
        },
        {
            'title': 'Data Analyst',
            'fit': 78,
            'summary': 'Analyze data to discover insights and support smarter business decisions.',
        },
    ]

    response = {
        'message': f'Thanks, {name}. Your assessment was received.',
        'profile': {
            'name': name,
            'education': education,
            'interests': interests,
            'skills': skills,
        },
        'matches': matches,
    }

    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
