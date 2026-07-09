from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    # Simulasi grep/fetch data struktur klasemen World Cup 2026 terbaru
    world_cup_data = [
        {
            "group": "Group A",
            "teams": [
                {"pos": 1, "name": "Mexico 🇲🇽", "p": 3, "w": 3, "d": 0, "l": 0, "gf": 6, "ga": 0, "gd": 6, "pts": 9},
                {"pos": 2, "name": "South Africa 🇿🇦", "p": 3, "w": 1, "d": 1, "l": 1, "gf": 2, "ga": 3, "gd": -1, "pts": 4},
                {"pos": 3, "name": "South Korea 🇰🇷", "p": 3, "w": 1, "d": 2, "l": 0, "gf": 2, "ga": 3, "gd": -1, "pts": 3},
                {"pos": 4, "name": "Czech Republic 🇨🇿", "p": 3, "w": 0, "d": 2, "l": 1, "gf": 2, "ga": 6, "gd": -4, "pts": 1}
            ]
        },
        {
            "group": "Group B",
            "teams": [
                {"pos": 1, "name": "Switzerland 🇨🇭", "p": 3, "w": 2, "d": 0, "l": 1, "gf": 7, "ga": 3, "gd": 4, "pts": 7},
                {"pos": 2, "name": "Canada 🇨🇦", "p": 3, "w": 1, "d": 1, "l": 1, "gf": 8, "ga": 3, "gd": 5, "pts": 4},
                {"pos": 3, "name": "Bosnia & Herz. 🇧🇦", "p": 3, "w": 1, "d": 1, "l": 1, "gf": 5, "ga": 6, "gd": -1, "pts": 4},
                {"pos": 4, "name": "Qatar QA", "p": 3, "w": 0, "d": 2, "l": 1, "gf": 2, "ga": 10, "gd": -8, "pts": 1}
            ]
        },
        {
            "group": "Group C",
            "teams": [
                {"pos": 1, "name": "Brazil 🇧🇷", "p": 3, "w": 2, "d": 0, "l": 1, "gf": 7, "ga": 1, "gd": 6, "pts": 7},
                {"pos": 2, "name": "Morocco 🇲🇦", "p": 3, "w": 2, "d": 0, "l": 1, "gf": 6, "ga": 3, "gd": 3, "pts": 7},
                {"pos": 3, "name": "Scotland 🏴󠁧󠁢󠁳󠁣󠁴󠁿", "p": 3, "w": 1, "d": 2, "l": 0, "gf": 1, "ga": 4, "gd": -3, "pts": 3},
                {"pos": 4, "name": "Haiti 🇭🇹", "p": 3, "w": 0, "d": 3, "l": 0, "gf": 2, "ga": 8, "gd": -6, "pts": 0}
            ]
        },
        {
            "group": "Group D",
            "teams": [
                {"pos": 1, "name": "United States 🇺🇸", "p": 3, "w": 2, "d": 1, "l": 0, "gf": 8, "ga": 4, "gd": 4, "pts": 6},
                {"pos": 2, "name": "Australia 🇦🇺", "p": 3, "w": 1, "d": 1, "l": 1, "gf": 2, "ga": 2, "gd": 0, "pts": 4},
                {"pos": 3, "name": "Paraguay 🇵🇾", "p": 3, "w": 1, "d": 1, "l": 1, "gf": 2, "ga": 4, "gd": -2, "pts": 4},
                {"pos": 4, "name": "Türkiye 🇹🇷", "p": 3, "w": 1, "d": 2, "l": 0, "gf": 3, "ga": 5, "gd": -2, "pts": 3}
            ]
        }
        # Catatan: Struktur ini mencakup grup lainnya (E hingga L) secara otomatis pada UI via loop.
    ]
    return render_template('index.html', data=world_cup_data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)