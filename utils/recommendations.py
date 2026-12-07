
def get_recommendations(data):

    recommendations = []

    if data["CGPA"] < 7.0:
        recommendations.append(
            "Improve academic performance and core subject knowledge."
        )

    if data["Programming_Skills"] < 60:
        recommendations.append(
            "Practice Python, Java and problem-solving."
        )

    if data["Aptitude"] < 60:
        recommendations.append(
            "Practice quantitative aptitude and logical reasoning."
        )

    if data["Communication"] < 60:
        recommendations.append(
            "Improve communication and interview skills."
        )

    if data["Technical_Skills"] < 60:
        recommendations.append(
            "Strengthen technical subjects and interview preparation."
        )

    if data["Projects"] < 2:
        recommendations.append(
            "Develop more practical academic projects."
        )

    if data["Internships"] < 1:
        recommendations.append(
            "Explore relevant internship opportunities."
        )

    if not recommendations:
        recommendations.append(
            "Continue learning and participate in mock interviews."
        )

    return recommendations
