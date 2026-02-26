from flask import Flask, jsonify
from app.utils import generate_dataframe, compute_average_score

app = Flask(__name__)

@app.route("/data")
def data_endpoint():
    df = generate_dataframe()
    avg_score = compute_average_score(df)
    return jsonify({
        "data": df.to_dict(orient="records"),
        "average_score": avg_score
    })

if __name__ == "__main__":
    app.run(debug=True)
