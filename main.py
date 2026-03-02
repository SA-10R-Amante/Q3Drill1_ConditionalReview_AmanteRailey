from pyscript import document

def compute_average(event):
    try:
        # Get the input values
        score1 = float(document.getElementById("score1").value)
        score2 = float(document.getElementById("score2").value)

        # Compute average
        average = (score1 + score2) / 2

        # Determine pass/fail
        if average >= 90:
            grade = "Good Job!"
            passed = "Yes"
        elif average >= 80:
            grade = "Nice!"
            passed = "Yes"
        elif average >= 75:
            grade = "Its Okay! (Passing)"
            passed = "Yes"
        elif average >= 60:
            grade = "Lowkey cooked"
            passed = "No"
        else:
            grade = "Cooked"
            passed = "No"

        # Display results
        document.getElementById("average").innerText = str(round(average, 2))
        document.getElementById("result").innerText = passed

    except:
        document.getElementById("average").innerText = "Error"
        document.getElementById("result").innerText = "Invalid input"