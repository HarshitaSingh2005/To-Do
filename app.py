from flask import Flask, render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']="sqlite:///todo.db"
db=SQLAlchemy(app)

class Todo(db.Model): 
    sno=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(200),nullable=False)
    desc=db.Column(db.String(500),nullable=False)
    date_created=db.Column(db.DateTime,default=datetime.utcnow)

    def __repr__(self)->str:
        return f"{self.sno}-{self.title}"


@app.route('/',methods=['GET', 'POST'])#@app.route("/product i can make so many things like homw contact")
def product():#THIS IS POST REQUEST
    if request.method=='POST':
        title=request.form['title']
        desc=request.form['desc']
        todo=Todo(title=title,desc=desc)
        db.session.add(todo)
        db.session.commit()#changes willl be commited
    allTodo = Todo.query.all()
    return render_template('index.html', allTodo=allTodo )#it will take index.html from template and render it

     
@app.route('/updatee/<int:sno>', methods=['GET', 'POST'])
def update(sno):
    todo = Todo.query.filter_by(sno=sno).first()
    if request.method == 'POST':
        todo.title = request.form['title']
        todo.desc = request.form['desc']
        db.session.commit()
        return redirect('/')
    
    return render_template('update.html', todo=todo )

@app.route('/delete/<int:sno>')#delete will take int
def delete(sno):#jo bhi serieal no. aayega delete kar dege
    todo = Todo.query.filter_by(sno=sno).first()
    db.session.delete(todo)
    db.session.commit()
    return redirect("/")

if __name__ == "__main__": 
    app.run(debug=True, port=8000)#debug truw whenever you want to see error not user
 #Ont use in Production instead use Django
#  use this for development