from flask import request, jsonify
from ..models import User
from ..extensions import db
from . import api_bp


@api_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json() or {}
    username = data.get('username')
    if not username:
        return jsonify({'error': 'username required'}), 400
    if User.query.filter_by(username=username).first():
        return jsonify({'error': 'user exists'}), 400
    u = User(username=username)
    db.session.add(u)
    db.session.commit()
    return jsonify(u.to_dict()), 201


@api_bp.route('/users', methods=['GET'])
def list_users():
    users = User.query.all()
    return jsonify([u.to_dict() for u in users]), 200
