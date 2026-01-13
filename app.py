from flask import Flask, render_template, request
import pickle
import numpy as np
import math


app=Flask(__name__)
model2=pickle.load(open('model.pkl','rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    int_feature = [int(i) for i in request.form.values()]
    final_feature = np.array(int_feature).reshape(1, -1)

    prediction = model2.predict(final_feature)
    output = math.floor(prediction[0])

    return render_template(
        'index.html',
        prediction=f"Number of Weekly Rides: {output}"
    )


if __name__=='__main__':
    app.run(debug=True)
