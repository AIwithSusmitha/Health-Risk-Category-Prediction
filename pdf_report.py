from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.units import inch
from datetime import datetime


def generate_pdf(city_info, features, prediction,
                 filename="Health_Risk_Report.pdf"):

    doc = SimpleDocTemplate(
        filename,
        rightMargin=30,
        leftMargin=30,
        topMargin=30,
        bottomMargin=30
    )

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER
    title_style.textColor = colors.darkblue

    heading = styles["Heading2"]
    heading.textColor = colors.darkblue

    normal = styles["BodyText"]

    story = []

    # ======================================================
    # TITLE
    # ======================================================

    story.append(
        Paragraph(
            "🏥 <b>Health Risk Prediction Report</b>",
            title_style
        )
    )

    story.append(
        Paragraph(
            "<font color='grey'>AI Powered Health Risk Prediction System</font>",
            styles["Italic"]
        )
    )

    story.append(Spacer(1, 0.3 * inch))

    # ======================================================
    # LOCATION DETAILS
    # ======================================================

    story.append(Paragraph("Location Details", heading))

    location_table = Table([
        ["City", city_info["city"]],
        ["Country", city_info["country"]],
        ["Local Time", city_info["local_time"]]
    ], colWidths=[150, 280])

    location_table.setStyle(TableStyle([

        ("BACKGROUND", (0, 0), (-1, 0), colors.whitesmoke),

        ("GRID", (0, 0), (-1, -1), 1, colors.grey),

        ("BACKGROUND", (0, 0), (0, -1), colors.lightblue),

        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 8)

    ]))

    story.append(location_table)

    story.append(Spacer(1, 0.25 * inch))

    # ======================================================
    # WEATHER
    # ======================================================

    story.append(Paragraph("Weather Parameters", heading))

    weather = [

        ["Parameter", "Value"],

        ["Temperature", f"{features['temperature_celsius']} °C"],

        ["Humidity", f"{features['humidity']} %"],

        ["Wind Speed", f"{features['wind_kph']} km/h"],

        ["Pressure", f"{features['pressure_mb']} mb"],

        ["Visibility", f"{features['visibility_km']} km"],

        ["UV Index", features["uv_index"]]

    ]

    table = Table(weather)

    table.setStyle(TableStyle([

        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),

        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

        ("GRID", (0, 0), (-1, -1), 1, colors.black),

        ("BACKGROUND", (0, 1), (-1, -1), colors.beige),

        ("BOTTOMPADDING", (0, 0), (-1, 0), 10)

    ]))

    story.append(table)

    story.append(Spacer(1, 0.25 * inch))

    # ======================================================
    # AIR QUALITY
    # ======================================================

    story.append(Paragraph("Air Quality Parameters", heading))

    air = [

        ["Pollutant", "Value"],

        ["PM2.5", features["air_quality_PM2.5"]],

        ["PM10", features["air_quality_PM10"]],

        ["CO", features["air_quality_Carbon_Monoxide"]],

        ["NO₂", features["air_quality_Nitrogen_dioxide"]],

        ["SO₂", features["air_quality_Sulphur_dioxide"]],

        ["O₃", features["air_quality_Ozone"]]

    ]

    table = Table(air)

    table.setStyle(TableStyle([

        ("BACKGROUND", (0, 0), (-1, 0), colors.darkgreen),

        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

        ("GRID", (0, 0), (-1, -1), 1, colors.black),

        ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke),

        ("BOTTOMPADDING", (0, 0), (-1, 0), 10)

    ]))

    story.append(table)

    story.append(Spacer(1, 0.3 * inch))

    # ======================================================
    # HEALTH RISK
    # ======================================================

    story.append(Paragraph("Predicted Health Risk", heading))

    color = colors.green

    if prediction == "Moderate":
        color = colors.orange

    elif prediction == "High":
        color = colors.darkorange

    elif prediction == "Severe":
        color = colors.red

    risk = Table([["Health Risk", prediction]])

    risk.setStyle(TableStyle([

        ("BACKGROUND", (0, 0), (-1, -1), color),

        ("TEXTCOLOR", (0, 0), (-1, -1), colors.white),

        ("ALIGN", (0, 0), (-1, -1), "CENTER"),

        ("FONTSIZE", (0, 0), (-1, -1), 16),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 12)

    ]))

    story.append(risk)

    story.append(Spacer(1, 0.3 * inch))

    # ======================================================
    # RECOMMENDATIONS
    # ======================================================

    story.append(Paragraph("Health Recommendations", heading))

    if prediction == "Low":

        tips = [
            "Safe for outdoor activities.",
            "Air quality is good.",
            "No special precautions required."
        ]

    elif prediction == "Moderate":

        tips = [
            "Sensitive individuals should reduce outdoor exposure.",
            "Drink sufficient water.",
            "Monitor air quality updates."
        ]

    elif prediction == "High":

        tips = [
            "Wear a protective mask.",
            "Avoid prolonged outdoor exercise.",
            "Stay hydrated.",
            "Keep windows closed if possible."
        ]

    else:

        tips = [
            "Avoid outdoor activities.",
            "Wear an N95 mask if outdoors.",
            "Children and elderly should remain indoors.",
            "Keep doors and windows closed."
        ]

    for tip in tips:
        story.append(Paragraph(f"• {tip}", normal))

    story.append(Spacer(1, 0.4 * inch))

    # ======================================================
    # FOOTER
    # ======================================================

    story.append(
        Paragraph(
            f"<font color='grey'>Generated on: {datetime.now().strftime('%d %B %Y %I:%M %p')}</font>",
            styles["Italic"]
        )
    )

    story.append(
        Paragraph(
            "<font color='grey'>Health Risk Predictor | AI & WeatherAPI</font>",
            styles["Italic"]
        )
    )

    doc.build(story)

    return filename