from flask import Blueprint, jsonify, request

api_bp = Blueprint("api", __name__)
dices = [
    {"numberOfSides": 6},
    {"numberOfSides": 20}
]


@api_bp.route("dices", methods=["GET", "POST"])
def handle_dice_request():
    if request.method == "GET":
        return jsonify(available_dices=dices)

    try:
        payload = request.get_json()

        if payload is None:
            raise ValueError("Missing JSON payload")

        if "numberOfSides" not in payload:
            raise ValueError("Missing numberOfSides")

        try:
            number_of_sides = int(payload["numberOfSides"])
        except (ValueError, TypeError):
            raise ValueError("numberOfSides must be an integer")

        if number_of_sides <= 1:
            raise ValueError("Invalid numberOfSides")

        new_dice = {"numberOfSides": number_of_sides}

        if new_dice in dices:
            return jsonify(message="Dice already exists."), 409

        dices.append(new_dice)

        return jsonify(message="Dice created."), 201

    except ValueError as error:
        return jsonify(message=str(error)), 400
