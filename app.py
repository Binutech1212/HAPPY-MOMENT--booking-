
from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Happy Moment | Book Your Celebration</title>
<style>
* { box-sizing: border-box; }
body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #101b35;
    color: white;
}
header {
    text-align: center;
    padding: 55px 20px;
    background: linear-gradient(135deg, #101b35, #60401e);
}
h1 { color: #f5bd55; font-size: 42px; margin-bottom: 10px; }
header p { color: #f4e5c7; }
main { max-width: 650px; margin: 30px auto; padding: 20px; }
.card {
    background: #192746;
    border: 1px solid #9b753e;
    border-radius: 15px;
    padding: 25px;
}
h2 { color: #f5bd55; }
label { display: block; margin-top: 16px; }
input, select, textarea {
    width: 100%;
    padding: 13px;
    margin-top: 7px;
    border: 1px solid #64718a;
    border-radius: 7px;
    background: #101b35;
    color: white;
    font-size: 16px;
}
button {
    width: 100%;
    padding: 15px;
    margin-top: 22px;
    border: 0;
    border-radius: 8px;
    background: #e5a43c;
    color: #101b35;
    font-size: 17px;
    font-weight: bold;
}
footer { text-align: center; padding: 25px; color: #c8cbd3; }
</style>
</head>
<body>
<header>
    <h1>Happy Moment</h1>
    <p>Make Every Celebration Special ✨</p>
    <p>Luxury birthday decorations and unforgettable memories.</p>
</header>

<main>
<div class="card">
<h2>Book Your Celebration 🎂</h2>
<p>Tell us about your special day.</p>

<form id="bookingForm">
<label>Full Name</label>
<input id="name" required placeholder="Your full name">

<label>Phone Number</label>
<input id="phone" type="tel" required placeholder="Your phone number">

<label>Event Type</label>
<select id="event" required>
<option value="">Choose event type</option>
<option>Birthday</option>
<option>Surprise Decoration</option>
<option>Graduation</option>
<option>Proposal</option>
<option>Other</option>
</select>

<label>Decoration Package</label>
<select id="package" required>
<option value="">Choose a package</option>
<option>Simple</option>
<option>Standard</option>
<option>Premium</option>
<option>Custom Package</option>
</select>

<label>Event Date</label>
<input id="date" type="date" required>

<label>Event Location</label>
<input id="location" required placeholder="Where will the event happen?">

<label>Special Requests</label>
<textarea id="details" rows="4" placeholder="Describe your decoration ideas..."></textarea>

<button type="submit">Send Booking Request via WhatsApp</button>
</form>
</div>
</main>

<footer>
Happy Moment | Every Celebration Matters ❤️
<br>WhatsApp: +251 928 297 229
</footer>

<script>
document.getElementById("bookingForm").addEventListener("submit", function(e) {
    e.preventDefault();

    const fields = {
        name: document.getElementById("name").value.trim(),
        phone: document.getElementById("phone").value.trim(),
        event: document.getElementById("event").value,
        pack: document.getElementById("package").value,
        date: document.getElementById("date").value,
        location: document.getElementById("location").value.trim(),
        details: document.getElementById("details").value.trim()
    };

    const message =
        "HAPPY MOMENT BOOKING REQUEST%0A%0A" +
        "Name: " + encodeURIComponent(fields.name) + "%0A" +
        "Phone: " + encodeURIComponent(fields.phone) + "%0A" +
        "Event: " + encodeURIComponent(fields.event) + "%0A" +
        "Package: " + encodeURIComponent(fields.pack) + "%0A" +
        "Date: " + encodeURIComponent(fields.date) + "%0A" +
        "Location: " + encodeURIComponent(fields.location) + "%0A" +
        "Requests: " + encodeURIComponent(fields.details);

    window.open("https://wa.me/251928297229?text=" + message, "_blank");
});
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
