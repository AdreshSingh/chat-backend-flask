from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..models import Message, User
from ..extensions import db
from . import api_bp


@api_bp.route('/messages', methods=['GET'])
def list_messages():
    msgs = Message.query.order_by(Message.created_at.asc()).all()
    messages_data = []
    for m in msgs:
        msg_dict = m.to_dict()
        msg_dict['sender'] = m.user.name if m.user else 'Unknown'
        msg_dict['timestamp'] = msg_dict.pop('created_at')
        messages_data.append(msg_dict)
    return jsonify(messages_data), 200


@api_bp.route('/messages', methods=['POST'])
@jwt_required()
def create_message():
    user_id = get_jwt_identity()
    user = User.query.get(str(user_id))
    if not user:
        return jsonify({'error': 'user not found'}), 404

    data = request.get_json() or {}
    content = data.get('content')
    if not content:
        return jsonify({'error': 'content required'}), 400

    msg = Message(user_id=user.id, content=content)
    db.session.add(msg)
    db.session.commit()

    return jsonify(msg.to_dict()), 201
