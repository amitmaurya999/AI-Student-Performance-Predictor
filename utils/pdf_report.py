from reportlab.platypus import SimpleDocTemplate
from reportlab.platypus import Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_report(
        filename,
        prediction,
        grade,
        status,
        risk,
        attendance,
        study_hours,
        previous_marks,
        assignment,
        internal,
        participation,
        extra
):

    styles = getSampleStyleSheet()

    pdf = SimpleDocTemplate(filename)

    story = []

    story.append(
        Paragraph(
            "<b>AI-Powered Student Performance Predictor</b>",
            styles["Title"]
        )
    )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph(
            f"<b>Predicted Performance :</b> {prediction:.2f}%",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Grade :</b> {grade}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Status :</b> {status}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Risk Level :</b> {risk}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph("<b>Student Inputs</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(f"Attendance : {attendance}%", styles["Normal"])
    )

    story.append(
        Paragraph(f"Study Hours : {study_hours}", styles["Normal"])
    )

    story.append(
        Paragraph(f"Previous Marks : {previous_marks}", styles["Normal"])
    )

    story.append(
        Paragraph(f"Assignment Score : {assignment}", styles["Normal"])
    )

    story.append(
        Paragraph(f"Internal Marks : {internal}", styles["Normal"])
    )

    story.append(
        Paragraph(f"Class Participation : {participation}", styles["Normal"])
    )

    story.append(
        Paragraph(f"Extra Activities : {extra}", styles["Normal"])
    )

    pdf.build(story)