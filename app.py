from flask import Flask,render_template,request
from google import genai

client = genai.Client(api_key="AIzaSyAKqnNiblZp5G47PFUyuIvPfI1PZbYugnk")
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "model.pkl")
app = Flask(__name__)

@app.route('/',methods=['GET','POST'])
def index():
    if request.method == 'GET':
        return render_template("index.html")
    elif request.method == 'POST':
        v1=int(request.form['inp1'])
        v2=request.form['inp2']
        v3=request.form['inp3']
        v4=int(request.form['inp4'])
        v5=int(request.form['inp5'])
        v6=int(request.form['inp6'])
        v7=request.form['inp7']
        v8=request.form['inp8']
        v9=request.form['inp9']
        v10=request.form['inp10']
        v11=request.form['inp11']
        v12=int(request.form['inp12'])
        v13=request.form['inp13']


        response = client.models.generate_content(
            model="gemini-3-flash-preview", contents=f"Analyze the given student profile in detail and provide personalized career recommendations."
                                     f"student information is :{v1},{v2},{v3},{v4},{v5},{v6},{v7},{v8},{v9},{v10},{v11},{v12},{v13}."
                                             f"suggest the most suitable career paths."
                                             f"explain the reasons for each suggestion."
                                             f"create a structured 6-month learning plan."
                                             f"present the output in modern,attractive HTML format with basic animations."
        )
        result=response.text
        return render_template("result.html",res=result)

# app.run(debug=True)













