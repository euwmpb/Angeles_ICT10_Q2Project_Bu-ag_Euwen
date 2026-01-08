from pyscript import display
from js import document

school_name = "Our School"
description = "This website was created as part of the ICT 10 Second Quarter Project."

display(
    school_name + " is committed to providing quality education and developing students' skills.",
    target="school_info"
)

clubs = [
    "ICT Club",
    "Science Club",
    "Math Club",
    "Sports Club"
]

display("Available Clubs:", target="clubs_output")

for club in clubs:
    display("- " + club, target="clubs_output")

def calculateGWA(event=None):

    try:
        science = float(document.getElementById("science").value)
        math = float(document.getElementById("math").value)
        english = float(document.getElementById("english").value)
        filipino = float(document.getElementById("filipino").value)
        ict = float(document.getElementById("ict").value)
        pe = float(document.getElementById("pe").value)
    except:
        document.getElementById("result").innerText = "Please enter all grades"
        return

    grades = []
    grades.append(science)
    grades.append(math)
    grades.append(english)
    grades.append(filipino)
    grades.append(ict)
    grades.append(pe)

    units = (3, 3, 3, 3, 2, 2)

    total = grades[0] * units[0]
    total = total + grades[1] * units[1]
    total = total + grades[2] * units[2]
    total = total + grades[3] * units[3]
    total = total + grades[4] * units[4]
    total = total + grades[5] * units[5]

    unitTotal = units[0] + units[1] + units[2] + units[3] + units[4] + units[5]

    gwa = total / unitTotal

    info = document.getElementById("info")
    info.innerText = (
        "Name: " + document.getElementById("fname").value + " " +
        document.getElementById("lname").value + "\n"
        "Science: " + str(science) + "\n"
        "Math: " + str(math) + "\n"
        "English: " + str(english) + "\n"
        "Filipino: " + str(filipino) + "\n"
        "ICT: " + str(ict) + "\n"
        "PE: " + str(pe)
    )

    document.getElementById("result").innerText = "GWA: " + str(round(gwa, 2))

club_details = {
    "ICT Club": {
        "desc": "For Information Technology, Programming, Coding.",
        "time": "Friday 3:30PM",
        "place": "Computer Lab",
        "mod": "Mr. Balajadia.",
        "num": 25
    },
    "Science Club": {
        "desc": "For Physics, Chemistry, Biology.",
        "time": "Wednesday 3:30PM",
        "place": "Laboratory",
        "mod": "Ms. Trinidad",
        "num": 30
    },
    "Math Club": {
        "desc": "For Brainy people",
        "time": "Monday 3:30PM",
        "place": "Room 203",
        "mod": "Ms. Cristobal",
        "num": 20
    },
    "Varsity": {
        "desc": "For Basketball players",
        "time": "Thursday 4:30PM",
        "place": "Gym",
        "mod": "Coach Carter",
        "num": 35
    }
}

def showInfo(event=None):

    club = document.getElementById("club_select").value
    data = club_details[club]

    text = ""
    text = text + "Club Name: " + club + "\n"
    text = text + "Description: " + data["desc"] + "\n"
    text = text + "Meeting Time: " + data["time"] + "\n"
    text = text + "Location: " + data["place"] + "\n"
    text = text + "Moderator: " + data["mod"] + "\n"
    text = text + "Number of Members: " + str(data["num"])

    document.getElementById("output").innerText = text
