from flask import Flask, render_template,request
app = Flask(__name__)

@app.route('/',methods=['GET','POST'])
def home():

    bmi = None
    category = None

    if request.method == 'POST':
      try:

        height = float(request.form['height'])/100
        weight = float(request.form['weight'])
        bmi = round(weight/(height ** 2),2)

        if bmi < 18.5:
            category = "underWeight"
        elif bmi < 25:
            category = "Normal"
        elif bmi < 30:
            category = "OverWeight"
        else:
            category = "Obese"
      except:
        bmi = None
        category = "Invalid input"

    return render_template('index.html',bmi=bmi,category=category)
    
if __name__ == '__main__':
       app.run(debug=True)