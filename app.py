from flask  import Flask,request
from flask_mysqldb import MySQL
app=Flask(__name__)

app.config['MYSQL_MOST']='localhost'
app.config['MYSQL_USER']='root'
app.config['MYSQL_PASSWORD']='roottoor'
app.config['MYSQL_DB']='aug_cse'
mysql=MySQL(app)

@app.route("/")
def main():
    return("flask is running successfully")

@app.route('/save_blog',methods=["POST"])
def register_save():
    title=request.form['Title']
    content=request.form['content']
    cur=mysql.connection.cursor()
    sql="insert into blog(Title,content) values(%s,%s)"
    val=[title,content]
    cur.execute(sql,val)
    mysql.connection.commit()
    cur.close()
    return "success"

if __name__=='__main__':
    app.run()
