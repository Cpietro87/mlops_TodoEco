from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)
model = joblib.load('anomaly_detector.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        X = [[
            data['failed_logins'],
            data['bytes_transferred'],
            data['duration_seconds'],
            data['is_internal']
        ]]
        
        prediction = model.predict(X)[0]
        score = model.decision_function(X)[0]
        
        return jsonify({
            'anomaly': bool(prediction == -1),
            'score': float(score),
            'message': ' ANOMALÍA' 
                      if prediction == -1 
                      else '✓ Normal'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)