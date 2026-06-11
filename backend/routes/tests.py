"""AnimaMind - Rutas Tests Psicológicos"""
from flask import Blueprint, request, jsonify
from services.tests_service import get_all_tests, get_test_by_id

tests_bp = Blueprint('tests', __name__)

@tests_bp.route('/tests', methods=['GET'])
def get_tests():
    category = request.args.get('category', None)
    return jsonify(get_all_tests(category))

@tests_bp.route('/tests/<test_id>', methods=['GET'])
def get_test(test_id):
    test = get_test_by_id(test_id)
    if not test:
        return jsonify({'error': 'Test no encontrado'}), 404
    return jsonify(test)

@tests_bp.route('/tests/categories', methods=['GET'])
def get_categories():
    data = get_all_tests()
    return jsonify({'categories': data.get('categories', [])})
