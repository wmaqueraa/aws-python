from flask import Blueprint, render_template

from app.models.developer import Developer


home_bp = Blueprint("home", __name__)


@home_bp.route("/")
def index():
    developer = Developer(
        name="Wilmer Maquera Aquise",
        role="Full Stack .Net Core Developer",
        location="Lima, Peru",
        about=(
            "Developer enfocado en aplicaciones web con .Net Core, Angular y AWS. "
            "Disfruta construir productos mantenibles, claros y listos para escalar."
        ),
        skills=["Python", "Flask", "AWS", "SQLAlchemy", "Docker",".Net Core","Angular"],
        experience_years=15,
        email="wilmer.maquera@yahoo.com.pe",
        github="https://github.com/wmaqueraa",
    )
    return render_template("index.html", developer=developer)
