from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask import jsonify
from flask_migrate import Migrate

from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://vishal:123@localhost:5432/vishal'
db = SQLAlchemy(app)
migrate = Migrate(app,db)

class Students(db.Model):
    __tablename__ = "students"
    roll_no = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(),nullable = False)
    age = db.Column(db.Integer,nullable = False)
    student_class = db.Column("class",db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    # updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)#utc but postgres is ist

    
    def __repr__(self):
        return f"<Student : Roll No. : {self.roll_no}, Name : {self.name}, Age : {self.age}>"

    def to_dict(self):
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "age": self.age,
            "student_class": self.student_class,
            "creation_time" : self.created_at,
        }

if __name__ == '__main__': # it avoids the running of the code while importing
    with app.app_context():
        # if we are using migrate we don't need to write db.create_all()
        # db.create_all() # creates the table if it is not , if it is there it will do nothing
        if not Students.query.filter_by(roll_no = 1).first():
            Vishal = Students(roll_no = 1,name = 'Vishal Singh',age = 24,student_class = 18)
            db.session.add(Vishal) # use add_all for numerous objects
            db.session.commit()
            print("user created successfully")
        else:
            print("user already exists")

@app.route('/')

def index():
    # data = Students.query.first()
    # return 'Hello ' + data.name
    
    data = Students.query.all()
    print(data)
    # result = []
    # for d in data:
    #     result.append(d.to_dict())
    # return jsonify(result)
    return jsonify([d.to_dict() for d in data])

if __name__ == '__main__':
    app.run(debug=True)
    
    
'''
    object states - transient , pending and flush
    
    transient - when the object is created like user1 => User(name = "Jonh Cena")
    pending - when it is added => session.add(user1)
    flush - whenevere  a query invoked or commit happens
    
    rollback moves object from pending to transient state
'''