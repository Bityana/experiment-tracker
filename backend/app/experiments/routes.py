from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from .models import Experiment
from .schemas import ExperimentIn, ExperimentOut
from .extensions import db

exp_bp = Blueprint('experiments', __name__)

@exp_bp.route('/', methods=['GET'])
@login_required
def list_experiments():
    page = request.args.get('page', type=int, default=1)
    per_page = request.args.get('per_page', type=int, default=20)
    name = request.args.get('name', type=str)
    q = Experiment.query.filter_by(user_id=current_user.id)
    if name:
        q = q.filter(Experiment.name.ilike(f"%{name}%"))
    pag = q.order_by(Experiment.id.desc()).paginate(page, per_page)
    items = [ExperimentOut.from_orm(e).dict() for e in pag.items]
    return jsonify({"items": items, "total": pag.total, "pages": pag.pages})

@exp_bp.route('/', methods=['POST'])
@login_required
def create_experiment():
    data = ExperimentIn(**request.json)
    exp = Experiment(**data.dict(), user_id=current_user.id)
    db.session.add(exp)
    db.session.commit()
    return jsonify(ExperimentOut.from_orm(exp).dict()), 201
