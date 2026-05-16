from flask import Flask
from flask import render_template
from flask import request
from flask import jsonify

from search import search

app = Flask(__name__)

# Homepage
@app.route("/")
def home():

    return render_template("index.html")


# Search API
@app.route("/search", methods=["POST"])
def molecule_search():

    data = request.get_json()

    query = data.get("query")

    top_n = data.get("top_n", 10)

    try:

        results = search(query, top_n)

        return jsonify({

            "status": "success",

            "results": results
        })

    except Exception as e:

        return jsonify({

            "status": "error",

            "message": str(e)
        })


if __name__ == "__main__":

    app.run(debug=True)