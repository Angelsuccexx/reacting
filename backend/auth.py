from flask_jwt_extended import JWTManager, create_access_token, jwt_required
from werkzeug.security import generate_password_hash, check_password_hash

# User management
users_db = {}

@app.route('/api/auth/signup', methods=['POST'])
def signup():
    data = request.get_json()
    hashed_password = generate_password_hash(data['password'])
    users_db[data['email']] = {
        'password': hashed_password,
        'name': data['name'],
        'organization': data.get('organization', '')
    }
    return jsonify({'message': 'User created successfully'})

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    user = users_db.get(data['email'])
    if user and check_password_hash(user['password'], data['password']):
        access_token = create_access_token(identity=data['email'])
        return jsonify({'access_token': access_token})
    return jsonify({'error': 'Invalid credentials'}), 401